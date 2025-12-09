"""
统一的LLM配置模块
使用自定义API端点 (https://llmapi.paratera.com)
支持从config.json读取配置
"""
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# 加载环境变量
load_dotenv()

# 加载配置文件
CONFIG_FILE = Path(__file__).parent / "config.json"

def load_config():
    """从config.json加载配置"""
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"config.json文件格式错误: {str(e)}")
        except Exception as e:
            raise ValueError(f"读取config.json文件失败: {str(e)}")
    else:
        # 如果config.json不存在，提示用户
        example_file = CONFIG_FILE.parent / "config.json.example"
        if example_file.exists():
            raise ValueError(
                f"未找到config.json文件。\n"
                f"请复制config.json.example为config.json并填入您的API密钥。"
            )
        else:
            raise ValueError(
                f"未找到config.json文件。\n"
                f"请创建config.json文件并配置API密钥。"
            )

# 读取配置
_config = load_config()

# API配置（优先使用config.json，否则使用环境变量或默认值）
API_BASE_URL = _config.get("api_base_url", os.getenv("API_BASE_URL", "https://llmapi.paratera.com"))
API_KEY = _config.get("api_key", os.getenv("API_KEY", ""))
SERPER_API_KEY = _config.get("serper_api_key", os.getenv("SERPER_API_KEY", ""))

def get_llm(model: str = None, temperature: float = None, max_tokens: int = None):
    """
    获取配置好的LLM实例
    
    Args:
        model: 模型名称，如果为None则从config.json读取
        temperature: 温度参数，控制输出随机性 (0.0-1.0)，如果为None则从config.json读取
        max_tokens: 最大生成token数，如果为None则从config.json读取
        
    Returns:
        ChatOpenAI: 配置好的LLM实例
        
    Raises:
        ValueError: 如果API Key未配置
    """
    if not API_KEY:
        raise ValueError(
            "API_KEY未配置。\n"
            "请在config.json文件中设置: \"api_key\": \"your_api_key\""
        )
    
    # 使用参数值或配置文件中的值
    model_name = model or _config.get("model", "Qwen3-235B-A22B-Instruct-2507")
    temp = temperature if temperature is not None else _config.get("temperature", 0.7)
    max_toks = max_tokens if max_tokens is not None else _config.get("max_tokens", 2000)
    
    return ChatOpenAI(
        model=model_name,
        api_key=API_KEY,
        base_url=API_BASE_URL,
        temperature=temp,
        max_tokens=max_toks,
        timeout=60  # 设置超时时间为60秒
    )

def invoke_llm(prompt: str, system_prompt: str = None, model: str = None) -> str:
    """
    便捷函数：调用LLM并返回结果
    
    Args:
        prompt: 用户提示词
        system_prompt: 系统提示词（可选）
        model: 模型名称，如果为None则从config.json读取
        
    Returns:
        str: LLM返回的内容
        
    Raises:
        Exception: 如果调用失败
    """
    llm = get_llm(model=model)
    messages = []
    
    if system_prompt:
        messages.append(SystemMessage(content=system_prompt))
    
    messages.append(HumanMessage(content=prompt))
    
    try:
        result = llm.invoke(messages)
        return result.content.strip()
    except Exception as e:
        raise Exception(f"LLM调用失败: {str(e)}")

