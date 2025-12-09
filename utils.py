"""
通用工具函数
"""
from typing import Dict, Any, Optional
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def safe_get_state(state: Dict[str, Any], key: str, default: Any = None) -> Any:
    """
    安全地从状态字典中获取值
    
    Args:
        state: 状态字典
        key: 键名
        default: 默认值
        
    Returns:
        状态值或默认值
    """
    return state.get(key, default)


def create_error_response(field: str, error_msg: str, warning: Optional[str] = None) -> Dict[str, Any]:
    """
    创建统一的错误响应格式
    
    Args:
        field: 字段名
        error_msg: 错误消息
        warning: 警告消息（可选）
        
    Returns:
        错误响应字典
    """
    response = {field: "", "warning": error_msg}
    if warning:
        response["warning"] = warning
    return response


def log_error(agent_name: str, error: Exception, context: Optional[Dict] = None):
    """
    记录错误日志
    
    Args:
        agent_name: 智能体名称
        error: 异常对象
        context: 上下文信息（可选）
    """
    error_msg = f"{agent_name} 执行失败: {str(error)}"
    if context:
        error_msg += f" | 上下文: {context}"
    logger.error(error_msg, exc_info=True)

