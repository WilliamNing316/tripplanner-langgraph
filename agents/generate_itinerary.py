"""
生成旅行行程的智能体
"""
import json
from langchain_core.messages import HumanMessage, SystemMessage
from config import get_llm


def generate_itinerary(state):
    """
    根据用户偏好生成详细的旅行行程
    
    Args:
        state: 包含用户偏好的状态字典
        
    Returns:
        dict: 包含生成的行程信息
    """
    try:
        llm = get_llm(temperature=0.7, max_tokens=3000)
        
        preferences = state.get('preferences', {})
        preferences_text = state.get('preferences_text', '')
        
        system_prompt = """你是一位专业的旅行规划师，擅长根据用户的偏好创建详细、实用且个性化的旅行行程。
请确保行程包含：
1. 每天的详细安排（时间、地点、活动）
2. 推荐的餐厅和用餐时间
3. 适当的休息和自由活动时间
4. 交通建议
5. 预算考虑

请用中文回复，格式清晰易读。"""
        
        user_prompt = f"""请根据以下用户偏好，创建一份详细的旅行行程：

{preferences_text if preferences_text else json.dumps(preferences, indent=2, ensure_ascii=False)}

请为每一天创建详细的行程安排，包括：
- 上午、下午、晚上的活动安排
- 推荐的餐厅和美食
- 交通方式和时间
- 注意事项和建议"""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        result = llm.invoke(messages)
        itinerary = result.content.strip()
        
        return {"itinerary": itinerary}
        
    except Exception as e:
        error_msg = f"生成行程时出错: {str(e)}"
        return {"itinerary": "", "warning": error_msg}