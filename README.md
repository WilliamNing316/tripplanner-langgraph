# AI智能旅行规划器

欢迎使用 **AI智能旅行规划器**，这是一个基于Streamlit、LangGraph和Qwen API构建的模块化多智能体系统。该应用利用多个AI智能体根据用户偏好生成个性化旅行行程，并提供额外的旅行相关洞察。系统采用模块化设计，将各个智能体拆分为独立脚本，便于维护和扩展。

## 项目概述

AI智能旅行规划器使用LangGraph工作流管理一组智能体，这些智能体协同处理用户输入（如目的地、月份、天数等），生成详细的行程、活动建议、天气预报、打包清单、美食/文化推荐、有用链接和聊天界面。系统集成了Qwen API（通过paratera.com）和Google Serper API进行网络搜索。

## 功能特性
- ✈️ 生成详细的旅行行程，包含每日计划、用餐选项和休息时间
- 🎯 基于行程和偏好推荐独特的本地活动
- 🔗 获取目的地和月份的前5个旅行指南链接
- 🌤️ 提供天气预报、打包清单和美食/文化推荐
- 💬 提供对话式聊天功能，回答行程相关问题
- 📄 将行程导出为PDF文件

## 项目结构

```
Langgraph项目/
│
├── agents/                    # 智能体模块
│   ├── generate_itinerary.py      # 生成行程智能体
│   ├── recommend_activities.py   # 推荐活动智能体
│   ├── fetch_useful_links.py     # 获取链接智能体
│   ├── weather_forecaster.py      # 天气预报智能体
│   ├── packing_list_generator.py  # 打包清单智能体
│   ├── food_culture_recommender.py # 美食文化智能体
│   └── chat_agent.py              # 聊天智能体
│
├── config.py                 # LLM配置模块（统一管理API配置）
├── utils_export.py           # 工具函数（PDF导出等）
├── travel_agent.py           # 主应用文件（Streamlit界面和工作流）
├── requirements.txt          # 项目依赖
└── .env                      # 环境变量配置文件
```

- **agents/**: 包含各个智能体的独立Python脚本，实现模块化逻辑
- **config.py**: 统一的LLM配置模块，管理API密钥和端点
- **utils_export.py**: 共享工具函数（如PDF导出）
- **travel_agent.py**: 主Streamlit应用文件，编排工作流和UI
- **requirements.txt**: 项目依赖列表
- **.env**: 存储环境变量（API密钥等）

## 安装说明

### 前置要求
- Python 3.8 或更高版本
- API密钥（用于访问 https://llmapi.paratera.com）
- Google Serper API密钥（可选，用于获取有用链接功能）

### 安装步骤
1. 克隆或下载项目到本地
2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
3. 配置环境变量：
   - 在项目根目录创建 `.env` 文件
   - 添加以下配置：
     ```env
     # 必需：API密钥（用于paratera.com）
     API_KEY=your_api_key_here
     
     # 可选：Google Serper API密钥（用于获取有用链接）
     SERPER_API_KEY=your_serper_api_key_here
     ```

### 运行应用
1. 启动Streamlit应用：
   ```bash
   streamlit run travel_agent.py
   ```
2. 在浏览器中打开显示的URL（通常是 `http://localhost:8501`）

## 使用说明
1. 在表单中输入您的旅行偏好（目的地、月份、天数等）
2. 点击"🚀 生成旅行行程"按钮创建基础行程
3. 使用功能按钮获取附加信息（如活动建议、天气预报等）
4. 通过聊天界面询问关于行程的问题
5. 使用"📄 导出为PDF"按钮将行程导出为PDF文件

## 配置说明

### API配置
项目使用 `https://llmapi.paratera.com` 作为LLM API端点。您需要在 `.env` 文件中配置 `API_KEY`。

### 模型配置
默认使用 `qwen-turbo` 模型，您可以在 `config.py` 中修改模型名称和其他参数。

## Contributing
Feel free to fork this repository, submit issues, or create pull requests to enhance the project. Contributions to improve agent logic, UI, or add new features are welcome!

## License
This project is open-source. See the [LICENSE](LICENSE) file for details (if applicable).

## Acknowledgements
- Built with Streamlit, LangGraph, LangChain, and Ollama.
- Thanks to the open-source community for tools and libraries!

## Contact
For questions or support, reach out to me on LinkedIn: [Vikram Bhat](https://www.linkedin.com/in/vikrambhat249/) or open an issue in the repository.
