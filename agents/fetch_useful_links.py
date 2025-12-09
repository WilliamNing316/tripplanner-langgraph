"""
获取有用链接的智能体
使用Google Serper API搜索相关旅行信息
"""
from langchain_community.utilities import GoogleSerperAPIWrapper
from config import SERPER_API_KEY


def fetch_useful_links(state):
    """
    根据目的地和月份获取有用的旅行链接
    
    Args:
        state: 包含用户偏好的状态字典
        
    Returns:
        dict: 包含有用链接列表
    """
    try:
        # 检查API密钥
        if not SERPER_API_KEY:
            return {
                "useful_links": [],
                "warning": "未配置SERPER_API_KEY，无法获取链接。请在config.json文件中配置。"
            }
        
        search = GoogleSerperAPIWrapper(serper_api_key=SERPER_API_KEY)
        preferences = state.get('preferences', {})
        destination = preferences.get('destination', '')
        month = preferences.get('month', '')
        
        if not destination:
            return {
                "useful_links": [],
                "warning": "缺少目的地信息，无法搜索链接。"
            }
        
        # 构建搜索查询
        if month:
            query = f"{destination} {month} 旅行攻略 旅游指南"
        else:
            query = f"{destination} 旅行攻略 旅游指南"
        
        search_results = search.results(query)
        organic_results = search_results.get("organic", [])
        
        # 提取前5个结果
        links = []
        for result in organic_results[:5]:
            title = result.get("title", "无标题")
            link = result.get("link", "")
            if link:  # 只添加有效的链接
                links.append({
                    "title": title,
                    "link": link
                })
        
        if not links:
            return {
                "useful_links": [],
                "warning": "未找到相关链接，请稍后重试。"
            }
        
        return {"useful_links": links}
        
    except Exception as e:
        error_msg = f"获取链接时出错: {str(e)}"
        return {"useful_links": [], "warning": error_msg}