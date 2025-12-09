"""
聊天智能体 - 回答用户关于行程的问题
"""
import json
from langchain_core.messages import HumanMessage, SystemMessage
from config import get_llm


def chat_node(state):
    """
    根据用户问题提供关于行程的对话回复
    
    Args:
        state: 包含行程信息和用户问题的状态字典
        
    Returns:
        dict: 包含聊天回复和历史记录
    """
    try:
        llm = get_llm(temperature=0.8, max_tokens=1500)
        
        preferences = state.get('preferences', {})
        itinerary = state.get('itinerary', '')
        user_question = state.get('user_question', '')
        
        if not user_question:
            return {"chat_response": "请提出您的问题。", "chat_history": state.get('chat_history', [])}
        
        system_prompt = """你是一位友好、专业的旅行助手，擅长回答用户关于旅行行程的各种问题。
请根据提供的行程信息和用户偏好，给出准确、有用的建议。
保持回答简洁明了，语气友好自然。用中文回复。"""
        
        user_prompt = f"""用户偏好信息：
{json.dumps(preferences, indent=2, ensure_ascii=False)}

当前行程：
{itinerary if itinerary else '暂无行程信息'}

用户问题：
{user_question}

请针对用户的问题，基于上述信息给出有帮助的回答。"""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        result = llm.invoke(messages)
        response = result.content.strip()
        
        # 更新聊天历史
        chat_entry = {
            "question": user_question,
            "response": response
        }
        chat_history = state.get('chat_history', []) + [chat_entry]
        
        return {
            "chat_response": response,
            "chat_history": chat_history
        }
        
    except Exception as e:
        error_msg = f"生成回复时出错: {str(e)}"
        return {
            "chat_response": f"抱歉，处理您的问题时出现了错误。{error_msg}",
            "chat_history": state.get('chat_history', []),
            "warning": error_msg
        }