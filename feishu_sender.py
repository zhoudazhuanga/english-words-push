"""
飞书消息发送模块
使用飞书开放平台API发送消息
"""

import json
from typing import List, Dict
import lark_oapi as lark
from lark_oapi.api.im.v1 import (
    CreateMessageRequest,
    CreateMessageRequestBody,
)
from lark_oapi.api.message.v4 import (
    SendCardRequest,
    SendCardRequestBody,
)


class FeishuSender:
    """飞书消息发送器"""
    
    def __init__(self, app_id: str, app_secret: str, user_open_id: str = None):
        """
        初始化飞书发送器
        
        Args:
            app_id: 飞书应用的App ID
            app_secret: 飞书应用的App Secret
            user_open_id: 接收消息的用户Open ID（可选）
        """
        self.app_id = app_id
        self.app_secret = app_secret
        self.user_open_id = user_open_id
        
        # 创建飞书客户端
        self.client = lark.Client.builder() \
            .app_id(app_id) \
            .app_secret(app_secret) \
            .log_level(lark.LogLevel.INFO) \
            .build()
    
    def send_text_message(self, text: str) -> Dict:
        """
        发送文本消息
        
        Args:
            text: 文本内容
            
        Returns:
            发送结果
        """
        if not self.user_open_id:
            return {"success": False, "error": "未设置接收用户"}
        
        try:
            request = CreateMessageRequest.builder() \
                .receive_id(self.user_open_id) \
                .msg_type("text") \
                .request_body(
                    CreateMessageRequestBody.builder()
                        .content(json.dumps({"text": text}))
                        .build()
                ) \
                .build()
            
            response = self.client.im.v1.message.create(request)
            
            if response.success():
                return {"success": True, "message_id": response.data.message_id}
            else:
                return {
                    "success": False, 
                    "error": f"Code: {response.code}, Msg: {response.msg}"
                }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def send_card_message(self, card_content: Dict) -> Dict:
        """
        发送卡片消息
        
        Args:
            card_content: 卡片内容（字典格式）
            
        Returns:
            发送结果
        """
        if not self.user_open_id:
            return {"success": False, "error": "未设置接收用户"}
        
        try:
            request = CreateMessageRequest.builder() \
                .receive_id(self.user_open_id) \
                .msg_type("interactive") \
                .request_body(
                    CreateMessageRequestBody.builder()
                        .content(json.dumps(card_content))
                        .build()
                ) \
                .build()
            
            response = self.client.im.v1.message.create(request)
            
            if response.success():
                return {"success": True, "message_id": response.data.message_id}
            else:
                return {
                    "success": False,
                    "error": f"Code: {response.code}, Msg: {response.msg}"
                }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def send_words_card(self, words: List[Dict]) -> Dict:
        """
        发送每日单词学习卡片
        
        Args:
            words: 单词列表
            
        Returns:
            发送结果
        """
        card = self._build_words_card(words)
        return self.send_card_message(card)
    
    def _build_words_card(self, words: List[Dict]) -> Dict:
        """
        构建单词学习卡片
        
        Args:
            words: 单词列表
            
        Returns:
            卡片内容字典
        """
        # 构建卡片元素
        elements = [
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": "**📚 每日英语单词学习**\n\n坚持学习，每天进步一点点！"
                }
            },
            {
                "tag": "hr"
            }
        ]
        
        # 添加每个单词的内容
        for word in words:
            word_element = {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": f"**{word['order']}. {word['word']}** {word['phonetic']}\n"
                              f"📖 {word['meaning']}\n"
                              f"💡 *例句:* {word['example']}\n"
                              f"🌐 *译文:* {word['translation']}\n"
                              f"📊 *难度:* {word['level']}\n"
                }
            }
            elements.append(word_element)
            elements.append({"tag": "hr"})
        
        # 添加日期信息
        from datetime import datetime
        date_str = datetime.now().strftime("%Y年%m月%d日")
        elements.append(
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": f"\n📅 {date_str}"
                }
            }
        )
        
        # 构建完整卡片
        card = {
            "config": {
                "wide_screen_mode": True
            },
            "header": {
                "title": {
                    "tag": "plain_text",
                    "content": "每日英语单词学习"
                },
                "template": "blue"
            },
            "elements": elements
        }
        
        return card


if __name__ == "__main__":
    # 测试代码
    from word_data_source import WordDataSource
    
    # 测试配置 - 需要替换为实际的飞书应用信息
    APP_ID = "your_app_id"
    APP_SECRET = "your_app_secret"
    USER_OPEN_ID = "your_user_open_id"
    
    # 创建发送器
    sender = FeishuSender(APP_ID, APP_SECRET, USER_OPEN_ID)
    
    # 获取单词
    ds = WordDataSource()
    words = ds.get_daily_words(3)
    
    # 发送单词卡片
    result = sender.send_words_card(words)
    print("发送结果:", result)
