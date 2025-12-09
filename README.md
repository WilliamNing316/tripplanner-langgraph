# ✈️ 旅行规划智能体系统

基于LangGraph和Qwen API构建的智能旅行规划系统，通过多个专业化AI智能体协同工作，为用户生成个性化旅行行程。

## 🚀 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置API密钥

1. 复制配置模板：
```bash
cp config.json.example config.json
```

2. 编辑 `config.json`，填入您的API密钥：
```json
{
  "api_key": "your_api_key_here",
  "serper_api_key": "your_serper_api_key_here"
}
```

### 运行应用

```bash
streamlit run travel_agent.py
```

浏览器将自动打开 `http://localhost:8501`

## ✨ 核心功能

- 📅 **智能行程生成** - 根据用户偏好生成详细旅行行程
- 🎯 **活动推荐** - 推荐独特的本地活动
- 🌤️ **天气预报** - 提供目的地天气信息和建议
- 🎒 **打包清单** - 生成个性化打包清单
- 🍽️ **美食文化** - 推荐当地美食和文化礼仪
- 🔗 **有用链接** - 搜索相关旅行信息
- 💬 **智能聊天** - 回答关于行程的问题
- 📄 **PDF导出** - 导出行程为PDF文件

## 🏗️ 技术栈

- **Python 3.8+**
- **Streamlit** - Web应用框架
- **LangGraph** - 工作流编排
- **LangChain** - LLM应用框架
- **Qwen API** - 大语言模型服务

## 📁 项目结构

```
Langgraph项目/
├── agents/              # 智能体模块
│   ├── generate_itinerary.py
│   ├── recommend_activities.py
│   ├── weather_forecaster.py
│   ├── packing_list_generator.py
│   ├── food_culture_recommender.py
│   ├── fetch_useful_links.py
│   └── chat_agent.py
├── config.py            # 配置管理
├── config.json          # API密钥配置
├── travel_agent.py      # 主应用
├── utils_export.py      # PDF导出工具
└── requirements.txt     # 依赖列表
```

## 📖 使用说明

1. 填写旅行偏好表单（目的地、月份、天数等）
2. 点击"🚀 生成旅行行程"按钮
3. 使用功能按钮获取附加信息
4. 通过聊天界面询问问题
5. 导出行程为PDF

## ⚙️ 配置说明

详细配置说明请参考 [CONFIG.md](CONFIG.md)

## 📝 注意事项

- `config.json` 包含敏感信息，已加入 `.gitignore`
- 请勿将 `config.json` 提交到代码仓库
- Google Serper API为可选功能，未配置不影响其他功能

## 📄 License

本项目为开源项目

## 👤 作者

William

---

**提示**: 首次使用前请确保已配置 `config.json` 文件中的API密钥
