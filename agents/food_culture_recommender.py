"""
美食文化推荐智能体
"""
from langchain_core.messages import HumanMessage, SystemMessage
from config import get_llm


def food_culture_recommender(state):
    """
    推荐目的地美食和文化信息
    
    Args:
        state: 包含用户偏好的状态字典
        
    Returns:
        dict: 包含美食和文化信息
    """
    try:
        llm = get_llm(temperature=0.7, max_tokens=2500)
        
        preferences = state.get('preferences', {})
        destination = preferences.get('destination', '')
        budget_type = preferences.get('budget_type', '中档')
        
        if not destination:
            return {
                "food_culture_info": "无法生成美食文化信息：缺少目的地信息。",
                "warning": "缺少目的地信息"
            }
        
        system_prompt = """你是一位专业的美食和文化顾问，擅长介绍世界各地的美食文化和当地习俗。
请提供以下信息：
1. 美食与餐饮：
   - 当地特色菜肴
   - 推荐餐厅（根据预算类型）
   - 用餐习惯和特色
   - 必尝美食清单

2. 文化与礼仪：
   - 重要的文化习俗
   - 社交礼仪和注意事项
   - 禁忌和需要避免的行为
   - 当地人的生活方式

请用中文回复，格式清晰，分为"美食与餐饮"和"文化与礼仪"两个部分。"""
        
        user_prompt = f"""请为以下旅行提供详细的美食和文化信息：

目的地：{destination}
预算类型：{budget_type}

请提供该目的地的美食推荐、餐厅建议，以及重要的文化习俗和礼仪注意事项。"""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        result = llm.invoke(messages)
        food_culture_info = result.content.strip()
        
        return {"food_culture_info": food_culture_info}
        
    except Exception as e:
        error_msg = f"生成美食文化信息时出错: {str(e)}"
        return {"food_culture_info": "", "warning": error_msg}