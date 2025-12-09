"""
推荐活动的智能体
"""
import json
from langchain_core.messages import HumanMessage, SystemMessage
from config import get_llm


def recommend_activities(state):
    """
    基于行程和偏好推荐独特的本地活动
    
    Args:
        state: 包含行程和偏好信息的状态字典
        
    Returns:
        dict: 包含活动建议
    """
    try:
        llm = get_llm(temperature=0.8, max_tokens=2000)
        
        preferences = state.get('preferences', {})
        itinerary = state.get('itinerary', '')
        
        system_prompt = """你是一位专业的旅行活动推荐专家，擅长发现和推荐独特、有趣的本地活动。
请根据用户的行程和偏好，推荐适合的活动，包括：
- 文化体验活动
- 户外活动
- 娱乐活动
- 当地特色体验

请用中文回复，格式清晰，使用项目符号列表。"""
        
        user_prompt = f"""用户偏好：
{json.dumps(preferences, indent=2, ensure_ascii=False)}

当前行程：
{itinerary if itinerary else '暂无行程信息'}

请基于以上信息，推荐一些独特且适合的本地活动。如果可能，请按天组织建议。"""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        result = llm.invoke(messages)
        suggestions = result.content.strip()
        
        return {"activity_suggestions": suggestions}
        
    except Exception as e:
        error_msg = f"生成活动建议时出错: {str(e)}"
        return {"activity_suggestions": "", "warning": error_msg}