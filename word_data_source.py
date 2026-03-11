"""
英语单词数据源模块
提供每日单词学习内容
"""

import json
import random
from datetime import datetime, timedelta
from typing import List, Dict


class WordDataSource:
    """英语单词数据源类"""
    
    def __init__(self):
        self.words_data = self._load_words()
        self.daily_words_cache = {}
    
    def _load_words(self) -> List[Dict]:
        """加载单词数据"""
        # 基础单词库 - 可扩展为从文件或数据库加载
        words = [
            {"word": "serendipity", "phonetic": "/ˌserənˈdɪpɪti/", "meaning": "意外发现珍奇事物的运气；意外发现珍宝的运气", "example": "The discovery of penicillin was a pure serendipity.", "translation": "青霉素的发现纯粹是意外的运气。", "level": "高级"},
            {"word": "ephemeral", "phonetic": "/ɪˈfemərəl/", "meaning": "短暂的；转瞬即逝的", "example": "Fashions are ephemeral, changing with every season.", "translation": "时尚是短暂的，每个季节都在变化。", "level": "中级"},
            {"word": "resilience", "phonetic": "/rɪˈzɪliəns/", "meaning": "韧性；恢复力；适应力", "example": "She showed great resilience in the face of adversity.", "translation": "她在面对逆境时表现出了极大的韧性。", "level": "中级"},
            {"word": "eloquent", "phonetic": "/ˈeləkwənt/", "meaning": "雄辩的；有说服力的", "example": "He gave an eloquent speech about the importance of education.", "translation": "他就教育的重要性发表了一篇雄辩的演讲。", "level": "中级"},
            {"word": "meticulous", "phonetic": "/məˈtɪkjələs/", "meaning": "一丝不苟的；小心谨慎的", "example": "She is meticulous about her appearance and always looks perfect.", "translation": "她对外表一丝不苟，总是看起来完美无瑕。", "level": "中级"},
            {"word": "ubiquitous", "phonetic": "/juːˈbɪkwɪtəs/", "meaning": "无处不在的；普遍存在的", "example": "Smartphones have become ubiquitous in modern society.", "translation": "智能手机在现代社会中已经变得无处不在。", "level": "高级"},
            {"word": "pragmatic", "phonetic": "/præɡˈmætɪk/", "meaning": "务实的；实用的", "example": "We need a pragmatic approach to solve this problem.", "translation": "我们需要用务实的方法来解决这个问题。", "level": "中级"},
            {"word": "ambiguous", "phonetic": "/æmˈbɪɡjuəs/", "meaning": "模棱两可的；含糊不清的", "example": "The ending of the movie was ambiguous and left viewers confused.", "translation": "电影的结局模棱两可，让观众感到困惑。", "level": "中级"},
            {"word": "intrinsic", "phonetic": "/ɪnˈtrɪnzɪk/", "meaning": "固有的；内在的；本质的", "example": "Math is an intrinsic part of the curriculum.", "translation": "数学是课程中固有的一部分。", "level": "高级"},
            {"word": "profound", "phonetic": "/prəˈfaʊnd/", "meaning": "深刻的；意义深远的", "example": "The book had a profound influence on my thinking.", "translation": "这本书对我的思想产生了深远的影响。", "level": "中级"},
            {"word": "novel", "phonetic": "/ˈnɒvl/", "meaning": "新颖的；新奇的", "example": "She came up with a novel approach to the problem.", "translation": "她想出了解决这个问题的新颖方法。", "level": "初级"},
            {"word": "vital", "phonetic": "/ˈvaɪtl/", "meaning": "至关重要的；充满活力的", "example": "It is vital that we act quickly.", "translation": "我们迅速行动是至关重要的。", "level": "初级"},
            {"word": "crucial", "phonetic": "/ˈkruːʃl/", "meaning": "至关重要的；决定性的", "example": "This is a crucial moment for our company.", "translation": "这对我们公司来说是一个关键时刻。", "level": "初级"},
            {"word": "enhance", "phonetic": "/ɪnˈhɑːns/", "meaning": "提高；增强；改善", "example": "The new software will enhance productivity.", "translation": "新软件将提高生产力。", "level": "初级"},
            {"word": "facilitate", "phonetic": "/fəˈsɪlɪteɪt/", "meaning": "促进；使便利；使容易", "example": "The new policy will facilitate trade between countries.", "translation": "新政策将促进国家之间的贸易。", "level": "中级"},
            {"word": "comprehensive", "phonetic": "/ˌkɒmprɪˈhensɪv/", "meaning": "全面的；综合的", "example": "We need a comprehensive review of the situation.", "translation": "我们需要对局势进行全面审查。", "level": "中级"},
            {"word": "sophisticated", "phonetic": "/səˈfɪstɪkeɪtɪd/", "meaning": "复杂的；精密的；老练的", "example": "The company uses sophisticated technology.", "translation": "这家公司使用先进的技术。", "level": "高级"},
            {"word": "intuitive", "phonetic": "/ɪnˈtjuːɪtɪv/", "meaning": "直觉的；易懂的", "example": "The interface is intuitive and easy to use.", "translation": "界面直观易用。", "level": "中级"},
            {"word": "innovative", "phonetic": "/ˈɪnəvətɪv/", "meaning": "创新的；革新的", "example": "The company is known for its innovative products.", "translation": "这家公司以其创新产品而闻名。", "level": "中级"},
            {"word": "sustainable", "phonetic": "/səˈsteɪnəbl/", "meaning": "可持续的；可维持的", "example": "We need to develop sustainable energy sources.", "translation": "我们需要开发可持续的能源。", "level": "中级"}
        ]
        return words
    
    def get_daily_words(self, count: int = 3) -> List[Dict]:
        """
        获取每日单词
        使用日期作为随机种子，确保同一天获取的单词相同
        """
        today = datetime.now().strftime("%Y-%m-%d")
        
        # 如果今天的单词已经缓存，直接返回
        if today in self.daily_words_cache:
            return self.daily_words_cache[today]
        
        # 使用日期作为随机种子
        random.seed(today)
        selected_words = random.sample(self.words_data, min(count, len(self.words_data)))
        
        # 添加学习顺序
        for idx, word in enumerate(selected_words, 1):
            word['order'] = idx
        
        self.daily_words_cache[today] = selected_words
        return selected_words
    
    def get_word_by_date(self, date: str, count: int = 3) -> List[Dict]:
        """
        根据指定日期获取单词
        date格式: YYYY-MM-DD
        """
        random.seed(date)
        selected_words = random.sample(self.words_data, min(count, len(self.words_data)))
        
        for idx, word in enumerate(selected_words, 1):
            word['order'] = idx
        
        return selected_words
    
    def get_random_words(self, count: int = 5) -> List[Dict]:
        """获取随机单词"""
        selected_words = random.sample(self.words_data, min(count, len(self.words_data)))
        
        for idx, word in enumerate(selected_words, 1):
            word['order'] = idx
        
        return selected_words
    
    def add_word(self, word: Dict) -> None:
        """添加新单词到词库"""
        self.words_data.append(word)
    
    def get_word_count(self) -> int:
        """获取词库中单词总数"""
        return len(self.words_data)


if __name__ == "__main__":
    # 测试代码
    ds = WordDataSource()
    print(f"词库中共有 {ds.get_word_count()} 个单词")
    print("\n今日单词：")
    daily_words = ds.get_daily_words(3)
    for word in daily_words:
        print(f"{word['order']}. {word['word']} {word['phonetic']}")
        print(f"   {word['meaning']}")
        print(f"   例句: {word['example']}")
        print(f"   译文: {word['translation']}")
        print(f"   难度: {word['level']}\n")
