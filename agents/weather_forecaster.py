"""
天气预报智能体
"""
from langchain_core.messages import HumanMessage, SystemMessage
from config import get_llm


def weather_forecaster(state):
    """
    根据目的地和月份提供详细的天气预报
    
    Args:
        state: 包含用户偏好的状态字典
        
    Returns:
        dict: 包含天气预报信息
    """
    try:
        llm = get_llm(temperature=0.5, max_tokens=1500)
        
        preferences = state.get('preferences', {})
        destination = preferences.get('destination', '')
        month = preferences.get('month', '')
        duration = preferences.get('duration', 7)
        
        if not destination or not month:
            return {
                "weather_forecast": "无法生成天气预报：缺少目的地或月份信息。",
                "warning": "缺少必要信息"
            }
        
        system_prompt = """你是一位专业的气象和旅行顾问，擅长提供详细的天气预报和旅行建议。
请提供准确、实用的天气信息，包括：
- 平均温度和温度范围
- 降水情况
- 天气特点
- 适合的服装建议
- 旅行注意事项

请用中文回复，格式清晰易读。"""
        
        user_prompt = f"""请为以下旅行提供详细的天气预报和建议：

目的地：{destination}
旅行月份：{month}
旅行天数：{duration}天

请提供详细的天气信息，包括温度、降水、天气特点，以及针对该目的地的旅行建议。"""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        result = llm.invoke(messages)
        forecast = result.content.strip()
        
        return {"weather_forecast": forecast}
        
    except Exception as e:
        error_msg = f"生成天气预报时出错: {str(e)}"
        return {"weather_forecast": "", "warning": error_msg}