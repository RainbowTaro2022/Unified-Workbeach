"""
AI自然语言处理工具包
集文本分析、情感识别、实体提取等NLP能力
"""
import logging
import os
import sys
import traceback
from colorama import Fore, Style

try:
    # 尝试加载本地模型
    LOCAL_MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "distilbert-base-uncased-finetuned-sst-2-english")
    if os.path.exists(LOCAL_MODEL_PATH):
        self.sentiment_analyzer = pipeline("sentiment-analysis", model=LOCAL_MODEL_PATH)
        print(f"✅ 从本地路径加载模型: {LOCAL_MODEL_PATH}")
    else:
        print(f"❌ 本地模型未找到: {LOCAL_MODEL_PATH}")
        print("提示：请将模型文件下载到该目录，或选择其他功能")
except Exception as e:
    print(f"⚠️ 模型加载失败: {str(e)}")
    print("详细错误:")
    traceback.print_exc()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NLPToolkit:
    """HuggingFace Transformers + spaCy 的综合NLP解决方案"""
    
    def __init__(self):
        self.LOCAL_MODEL_PATH = Path(__file__).parent / "models" / "distilbert-base-uncased-finetuned-sst-2-english"
        self.logger = logging.getLogger(__name__)
        
        # 尝试加载本地模型，失败时使用降级方案
        try:
            from transformers import pipeline
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis", 
                model=str(self.LOCAL_MODEL_PATH.resolve())
            )
        except (ImportError, OSError) as e:
            logger.error(f"模型加载失败: {e}")
            logger.info("使用降级基础情感分析功能")
            self.sentiment_analyzer = self._fallback_sentiment_analysis
            
        # 尝试加载spaCy模型，失败时使用占位符
        try:
            self.ner_model = spacy.load("en_core_web_sm")
        except OSError as e:
            logger.error(f"NER模型加载失败: {e}")
            self.ner_model = None

    def analyze_sentiment(self, text):
        """执行文本情感分析，包含完整的异常处理"""
        try:
            result = self.sentiment_analyzer(text)
            return result
        except Exception as e:
            self.logger.error(f"情感分析失败: {str(e)}")
            return [{"label": "ERROR", "score": 0.0}]

    def extract_entities(self, text):
        """提取文本中的命名实体，包含完整的异常处理"""
        if self.ner_model is None:
            self.logger.warning("NER模型不可用")
            return []
                
        try:
            doc = self.ner_model(text)
            return [(ent.text, ent.label_) for ent in doc.ents]
        except Exception as e:
            self.logger.error(f"实体提取失败: {str(e)}")
            return []
                
    def _fallback_sentiment_analysis(self, text):
        """基础情感分析降级方案（基于关键词）"""
        positive_keywords = ["good", "great", "excellent", "positive", "happy"]
        negative_keywords = ["bad", "poor", "terrible", "negative", "sad"]
            
        text_lower = text.lower()
        pos_count = sum(1 for word in positive_keywords if word in text_lower)
        neg_count = sum(1 for word in negative_keywords if word in text_lower)
            
        if pos_count > neg_count:
            return [{"label": "POSITIVE", "score": 0.8}]
        elif neg_count > pos_count:
            return [{"label": "NEGATIVE", "score": 0.8}]
        else:
            return [{"label": "NEUTRAL", "score": 0.5}]