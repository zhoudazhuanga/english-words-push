"""
GitHub Actions 专用的推送脚本
简化版本，专为CI/CD环境优化
"""

import os
import sys
from dotenv import load_dotenv
from word_data_source import WordDataSource
from feishu_sender import FeishuSender
from datetime import datetime


def main():
    """GitHub Actions 入口函数"""
    print("\n" + "="*60)
    print("📚 GitHub Actions - 每日英语单词推送")
    print("="*60 + "\n")
    
    try:
        # 加载环境变量（优先从环境变量读取，否则从.env文件读取）
        app_id = os.getenv('FEISHU_APP_ID')
        app_secret = os.getenv('FEISHU_APP_SECRET')
        user_open_id = os.getenv('FEISHU_USER_OPEN_ID')
        
        # 如果环境变量为空，尝试从.env文件加载
        if not all([app_id, app_secret, user_open_id]):
            load_dotenv()
            app_id = os.getenv('FEISHU_APP_ID')
            app_secret = os.getenv('FEISHU_APP_SECRET')
            user_open_id = os.getenv('FEISHU_USER_OPEN_ID')
        
        # 验证配置
        if not all([app_id, app_secret, user_open_id]):
            print("❌ 错误: 缺少必要的飞书配置信息")
            print("请在 GitHub Secrets 中配置:")
            print("  - FEISHU_APP_ID")
            print("  - FEISHU_APP_SECRET")
            print("  - FEISHU_USER_OPEN_ID")
            sys.exit(1)
        
        print(f"📅 开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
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
            
            # 返回成功状态码
            sys.exit(0)
        else:
            print(f"❌ 消息发送失败: {result.get('error', '未知错误')}\n")
            sys.exit(1)
            
    except Exception as e:
        print(f"\n❌ 推送过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
