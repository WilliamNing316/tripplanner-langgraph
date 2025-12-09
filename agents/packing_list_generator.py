"""
打包清单生成智能体
"""
from langchain_core.messages import HumanMessage, SystemMessage
from config import get_llm


def packing_list_generator(state):
    """
    根据旅行类型、目的地和月份生成详细的打包清单
    
    Args:
        state: 包含用户偏好的状态字典
        
    Returns:
        dict: 包含打包清单
    """
    try:
        llm = get_llm(temperature=0.6, max_tokens=2000)
        
        preferences = state.get('preferences', {})
        holiday_type = preferences.get('holiday_type', '一般')
        destination = preferences.get('destination', '')
        month = preferences.get('month', '')
        duration = preferences.get('duration', 7)
        num_people = preferences.get('num_people', '1人')
        
        system_prompt = """你是一位专业的旅行打包顾问，擅长根据旅行类型、目的地、季节和天数创建详细的打包清单。
请考虑以下方面：
- 服装（根据天气和活动类型）
- 个人护理用品
- 电子设备
- 旅行证件和重要文件
- 药品和急救用品
- 旅行类型特定的物品

请用中文回复，按类别组织，使用清晰的格式。"""
        
        user_prompt = f"""请为以下旅行生成详细的打包清单：

旅行类型：{holiday_type}
目的地：{destination}
旅行月份：{month}
旅行天数：{duration}天
人数：{num_people}

请根据这些信息，生成一份全面且实用的打包清单。"""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        result = llm.invoke(messages)
        packing_list = result.content.strip()
        
        return {"packing_list": packing_list}
        
    except Exception as e:
        error_msg = f"生成打包清单时出错: {str(e)}"
        return {"packing_list": "", "warning": error_msg}