"""
定时任务调度模块
使用APScheduler实现每日定时推送
"""

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime
from pytz import timezone
import logging


class WordPushScheduler:
    """单词推送定时调度器"""
    
    def __init__(self, push_time: str = "09:00", timezone_str: str = "Asia/Shanghai"):
        """
        初始化调度器
        
        Args:
            push_time: 推送时间，格式为 "HH:MM"，默认 "09:00"
            timezone_str: 时区，默认 "Asia/Shanghai"
        """
        self.push_time = push_time
        self.timezone = timezone(timezone_str)
        self.scheduler = None
        
        # 设置日志
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
    
    def _parse_push_time(self) -> tuple:
        """
        解析推送时间
        
        Returns:
            (hour, minute) 元组
        """
        try:
            hour, minute = map(int, self.push_time.split(':'))
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError("时间格式错误")
            return hour, minute
        except Exception as e:
            self.logger.error(f"推送时间格式错误: {e}")
            return 9, 0  # 默认9点
    
    def start_blocking(self, job_func, *args, **kwargs):
        """
        启动阻塞式调度器（用于独立运行的程序）
        
        Args:
            job_func: 要执行的函数
            *args, **kwargs: 传递给job_func的参数
        """
        self.scheduler = BlockingScheduler(timezone=self.timezone)
        
        hour, minute = self._parse_push_time()
        
        # 添加定时任务 - 每天在指定时间执行
        self.scheduler.add_job(
            job_func,
            'cron',
            hour=hour,
            minute=minute,
            args=args,
            kwargs=kwargs,
            id='daily_word_push',
            name='每日单词推送',
            replace_existing=True
        )
        
        self.logger.info(f"定时任务已设置，每天 {self.push_time} 执行")
        
        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            self.logger.info("调度器已停止")
            self.scheduler.shutdown()
    
    def start_background(self, job_func, *args, **kwargs):
        """
        启动后台调度器（用于Web应用中）
        
        Args:
            job_func: 要执行的函数
            *args, **kwargs: 传递给job_func的参数
        """
        self.scheduler = BackgroundScheduler(timezone=self.timezone)
        
        hour, minute = self._parse_push_time()
        
        # 添加定时任务
        self.scheduler.add_job(
            job_func,
            'cron',
            hour=hour,
            minute=minute,
            args=args,
            kwargs=kwargs,
            id='daily_word_push',
            name='每日单词推送',
            replace_existing=True
        )
        
        self.scheduler.start()
        self.logger.info(f"后台调度器已启动，每天 {self.push_time} 执行")
    
    def stop(self):
        """停止调度器"""
        if self.scheduler and self.scheduler.running:
            self.scheduler.shutdown()
            self.logger.info("调度器已停止")
    
    def run_once_now(self, job_func, *args, **kwargs):
        """
        立即执行一次任务（用于测试）
        
        Args:
            job_func: 要执行的函数
            *args, **kwargs: 传递给job_func的参数
        """
        self.logger.info("立即执行任务...")
        try:
            result = job_func(*args, **kwargs)
            self.logger.info("任务执行完成")
            return result
        except Exception as e:
            self.logger.error(f"任务执行失败: {e}")
            raise


def main():
    """主函数 - 用于测试调度器"""
    def test_job():
        print(f"[{datetime.now()}] 执行定时任务: 推送每日单词")
        # 这里会调用实际的推送函数
    
    # 创建调度器
    scheduler = WordPushScheduler(push_time="09:00")
    
    # 测试立即执行
    print("测试立即执行任务:")
    scheduler.run_once_now(test_job)
    
    print("\n启动定时调度器（按Ctrl+C停止）:")
    scheduler.start_blocking(test_job)


if __name__ == "__main__":
    main()
