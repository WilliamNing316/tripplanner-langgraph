# 配置说明

## API配置

本项目使用 `https://llmapi.paratera.com` 作为LLM API端点。

### 环境变量配置

在项目根目录创建 `.env` 文件，添加以下配置：

```env
# 必需：API密钥（用于paratera.com）
API_KEY=your_api_key_here

# 或者使用以下变量名（二选一）
PARATERA_API_KEY=your_api_key_here

# 可选：Google Serper API密钥（用于获取有用链接功能）
SERPER_API_KEY=your_serper_api_key_here
```

### 模型配置

默认配置：
- **API端点**: `https://llmapi.paratera.com`
- **模型**: `qwen-turbo`
- **温度**: `0.7`
- **最大Token数**: `2000`
- **超时时间**: `60秒`

您可以在 `config.py` 中修改这些配置：

```python
def get_llm(model: str = "qwen-turbo", temperature: float = 0.7, max_tokens: int = 2000):
    # 修改参数以调整模型行为
    ...
```

### 功能说明

1. **生成行程** (`generate_itinerary.py`)
   - 根据用户偏好生成详细旅行行程
   - 包含每日安排、餐厅推荐、休息时间

2. **推荐活动** (`recommend_activities.py`)
   - 基于行程推荐独特的本地活动
   - 按天组织活动建议

3. **获取链接** (`fetch_useful_links.py`)
   - 使用Google Serper API搜索相关旅行信息
   - 需要配置 `SERPER_API_KEY`

4. **天气预报** (`weather_forecaster.py`)
   - 提供目的地天气预报
   - 包含温度、降水、服装建议

5. **打包清单** (`packing_list_generator.py`)
   - 根据旅行类型和目的地生成打包清单
   - 考虑天气、活动类型等因素

6. **美食文化** (`food_culture_recommender.py`)
   - 推荐当地美食和餐厅
   - 提供文化习俗和礼仪信息

7. **聊天助手** (`chat_agent.py`)
   - 回答用户关于行程的问题
   - 基于行程和偏好提供建议

## 故障排除

### API密钥未配置
如果看到 "LLM配置失败" 错误，请检查：
1. `.env` 文件是否存在
2. `API_KEY` 或 `PARATERA_API_KEY` 是否已正确配置
3. API密钥是否有效

### API调用失败
如果API调用失败，请检查：
1. 网络连接是否正常
2. API端点 `https://llmapi.paratera.com` 是否可访问
3. API密钥是否有效且有足够配额

### 获取链接功能不可用
如果"获取有用链接"功能不可用：
1. 检查是否配置了 `SERPER_API_KEY`
2. 确认Google Serper API密钥有效
3. 该功能为可选功能，不影响其他功能使用

