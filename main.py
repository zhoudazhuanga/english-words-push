"""
每日英语单词推送主程序
"""

import os
import sys
from dotenv import load_dotenv
from word_data_source import WordDataSource
from feishu_sender import FeishuSender
from scheduler import WordPushScheduler
from datetime import datetime


def push_daily_words():
    """推送每日单词的主函数"""
    try:
        # 加载环境变量
        load_dotenv()
        
        # 获取配置
        app_id = os.getenv('FEISHU_APP_ID')
        app_secret = os.getenv('FEISHU_APP_SECRET')
        user_open_id = os.getenv('FEISHU_USER_OPEN_ID')
        push_time = os.getenv('PUSH_TIME', '09:00')
        
        # 验证配置
        if not all([app_id, app_secret, user_open_id]):
            print("❌ 错误: 缺少必要的飞书配置信息")
            print("请在 .env 文件中设置 FEISHU_APP_ID, FEISHU_APP_SECRET, FEISHU_USER_OPEN_ID")
            return False
        
        print(f"\n{'='*60}")
        print(f"📚 开始推送每日英语单词 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}\n")
        
        # 获取每日单词
        print("📖 正在获取今日单词...")
        ds = WordDataSource()
        words = ds.get_daily_words(3)
        print(f"✅ 成功获取 {len(words)} 个单词\n")
        
        # 创建飞书发送器
        print("🚀 正在连接飞书...")
        sender = FeishuSender(app_id, app_secret, user_open_id)
        print("✅ 飞书连接成功\n")
        
        # 发送消息
        print("📤 正在发送消息...")
        result = sender.send_words_card(words)
        
        if result['success']:
            print("✅ 消息发送成功!")
            print(f"📨 消息ID: {result.get('message_id', 'N/A')}\n")
            
            # 打印今日单词
            print("📚 今日学习单词:")
            for word in words:
                print(f"  {word['order']}. {word['word']} - {word['meaning']}")
            
            print(f"\n{'='*60}")
            print("✨ 推送完成!")
            print(f"{'='*60}\n")
            return True
        else:
            print(f"❌ 消息发送失败: {result.get('error', '未知错误')}\n")
            return False
            
    except Exception as e:
        print(f"❌ 推送过程中发生错误: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def main():
    """主入口函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='每日英语单词推送程序')
    parser.add_argument(
        '--test',
        action='store_true',
        help='测试模式：立即执行一次推送（不启动定时任务）'
    )
    parser.add_argument(
        '--daemon',
        action='store_true',
        help='守护进程模式：启动定时调度器'
    )
    
    args = parser.parse_args()
    
    # 显示欢迎信息
    print("\n" + "="*60)
    print("📚 每日英语单词推送系统")
    print("="*60 + "\n")
    
    if args.test:
        # 测试模式：立即执行一次
        print("🧪 测试模式：立即执行一次推送\n")
        push_daily_words()
    elif args.daemon:
        # 守护进程模式：启动定时任务
        load_dotenv()
        push_time = os.getenv('PUSH_TIME', '09:00')
        
        print(f"🕐 守护进程模式：每天 {push_time} 定时推送\n")
        
        # 创建调度器
        scheduler = WordPushScheduler(push_time=push_time)
        
        # 启动定时调度器
        try:
            scheduler.start_blocking(push_daily_words)
        except KeyboardInterrupt:
            print("\n\n👋 程序已停止")
    else:
        # 默认：先测试一次，然后询问是否启动守护进程
        print("🎯 默认模式\n")
        print("选项:")
        print("  1) 立即执行一次推送（测试）")
        print("  2) 启动定时推送服务")
        print("  3) 退出\n")
        
        choice = input("请选择 (1/2/3): ").strip()
        
        if choice == '1':
            print()
            push_daily_words()
        elif choice == '2':
            load_dotenv()
            push_time = os.getenv('PUSH_TIME', '09:00')
            
            print(f"\n🕐 即将启动定时推送服务，每天 {push_time} 推送")
            print("按 Ctrl+C 可以停止服务\n")
            
            scheduler = WordPushScheduler(push_time=push_time)
            scheduler.start_blocking(push_daily_words)
        else:
            print("👋 再见！")


if __name__ == "__main__":
    main()
