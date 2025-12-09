"""
AI旅行规划器主应用
使用LangGraph构建多智能体系统，基于Qwen API提供智能旅行规划服务
"""
import streamlit as st
import json
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langchain_community.utilities import GoogleSerperAPIWrapper
from dotenv import load_dotenv
import os
from agents import (
    generate_itinerary,
    recommend_activities,
    fetch_useful_links,
    weather_forecaster,
    packing_list_generator,
    food_culture_recommender,
    chat_agent
)
from utils_export import export_to_pdf
from config import get_llm, SERPER_API_KEY

# 加载环境变量
load_dotenv()

# 配置页面
st.set_page_config(
    page_title="AI旅行规划器",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 初始化LLM（用于验证配置）
try:
    _ = get_llm()
except ValueError as e:
    st.error(f"❌ LLM配置失败: {str(e)}")
    st.info("💡 提示：请在config.json文件中配置API_KEY")
    st.info(f"📍 API端点: https://llmapi.paratera.com")
    st.stop()
except Exception as e:
    st.error(f"❌ LLM初始化失败: {str(e)}")
    st.stop()

# 初始化Google Serper API（可选，仅用于获取有用链接功能）
search = None
if SERPER_API_KEY:
    try:
        search = GoogleSerperAPIWrapper(serper_api_key=SERPER_API_KEY)
    except Exception as e:
        st.warning(f"⚠️ Serper API初始化失败: {str(e)}")
        st.info("💡 提示：部分功能（如获取有用链接）可能无法使用")
else:
    # 不显示警告，因为这是可选功能
    pass

# 定义状态结构
class GraphState(TypedDict):
    """LangGraph状态定义"""
    preferences_text: str  # 用户偏好的文本描述
    preferences: dict  # 用户偏好字典
    itinerary: str  # 生成的旅行行程
    activity_suggestions: str  # 活动建议
    useful_links: list[dict]  # 有用链接列表
    weather_forecast: str  # 天气预报
    packing_list: str  # 打包清单
    food_culture_info: str  # 美食文化信息
    chat_history: Annotated[list[dict], "List of question-response pairs"]  # 聊天历史
    user_question: str  # 用户问题
    chat_response: str  # 聊天回复

# ------------------- LangGraph工作流配置 -------------------

workflow = StateGraph(GraphState)

# 只添加主流程节点（生成行程）
# 其他节点（活动建议、链接、天气等）通过按钮直接调用，不通过工作流
workflow.add_node("generate_itinerary", generate_itinerary.generate_itinerary)

# 设置入口点和结束
workflow.set_entry_point("generate_itinerary")
workflow.add_edge("generate_itinerary", END)

# 编译图
graph = workflow.compile()

# ------------------- 用户界面 -------------------

st.markdown("# ✈️ 旅行规划智能体--by William")
st.markdown("---")
st.markdown("### 使用AI为您规划完美的旅行行程")

# 初始化会话状态
if "state" not in st.session_state:
    st.session_state.state = {
        "preferences_text": "",
        "preferences": {},
        "itinerary": "",
        "activity_suggestions": "",
        "useful_links": [],
        "weather_forecast": "",
        "packing_list": "",
        "food_culture_info": "",
        "chat_history": [],
        "user_question": "",
        "chat_response": ""
    }

# 旅行偏好表单
with st.form("travel_form", clear_on_submit=False):
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 📍 基本信息")
        destination = st.text_input("目的地 *", placeholder="例如：北京、东京、巴黎")
        month = st.selectbox(
            "旅行月份 *",
            ["一月", "二月", "三月", "四月", "五月", "六月",
             "七月", "八月", "九月", "十月", "十一月", "十二月"]
        )
        duration = st.slider("旅行天数 *", 1, 30, 7)
        num_people = st.selectbox("人数 *", ["1人", "2人", "3人", "4-6人", "7-10人", "10人以上"])
    
    with col2:
        st.markdown("#### 🎯 旅行偏好")
        holiday_type = st.selectbox(
            "旅行类型",
            ["任意", "聚会", "滑雪", "背包客", "家庭", "海滩", 
             "节庆", "冒险", "城市观光", "浪漫", "邮轮"]
        )
        budget_type = st.selectbox(
            "预算类型",
            ["经济型", "中档", "豪华", "背包客", "家庭"]
        )
        comments = st.text_area(
            "额外说明",
            placeholder="例如：希望包含博物馆、喜欢当地美食、需要无障碍设施等",
            height=100
        )
    
    submit_btn = st.form_submit_button("🚀 生成旅行行程", use_container_width=True)

if submit_btn:
    # 验证必填字段
    if not destination:
        st.error("❌ 请填写目的地")
        st.stop()
    
    # 构建偏好信息
    preferences_text = (
        f"目的地: {destination}\n"
        f"月份: {month}\n"
        f"天数: {duration}天\n"
        f"人数: {num_people}\n"
        f"类型: {holiday_type}\n"
        f"预算: {budget_type}\n"
        f"说明: {comments if comments else '无'}"
    )
    
    preferences = {
        "destination": destination,
        "month": month,
        "duration": duration,
        "num_people": num_people,
        "holiday_type": holiday_type,
        "budget_type": budget_type,
        "comments": comments if comments else ""
    }
    
    # 更新会话状态
    st.session_state.state.update({
        "preferences_text": preferences_text,
        "preferences": preferences,
        "chat_history": [],
        "user_question": "",
        "chat_response": "",
        "activity_suggestions": "",
        "useful_links": [],
        "weather_forecast": "",
        "packing_list": "",
        "food_culture_info": ""
    })
    
    # 生成行程
    with st.spinner("🤖 AI正在为您生成个性化旅行行程，请稍候..."):
        try:
            result = graph.invoke(st.session_state.state)
            st.session_state.state.update(result)
            
            if result.get("itinerary"):
                st.success("✅ 行程生成成功！")
                st.balloons()
            else:
                st.error("❌ 行程生成失败，请重试")
        except Exception as e:
            st.error(f"❌ 生成行程时出错: {str(e)}")
            st.exception(e)

# 显示行程和功能区域
if st.session_state.state.get("itinerary"):
    col_itin, col_chat = st.columns([3, 2])

    with col_itin:
        st.markdown("### 📅 旅行行程")
        st.markdown(st.session_state.state["itinerary"])

        # 功能按钮区域
        st.markdown("#### 🔧 附加功能")
        col_btn1, col_btn2, col_btn3, col_btn4, col_btn5 = st.columns(5)
        
        # 定义功能按钮配置
        agent_buttons = [
            ("🎯 活动建议", recommend_activities.recommend_activities, "正在获取活动建议..."),
            ("🔗 有用链接", fetch_useful_links.fetch_useful_links, "正在获取有用链接..."),
            ("🌤️ 天气预报", weather_forecaster.weather_forecaster, "正在获取天气预报..."),
            ("🎒 打包清单", packing_list_generator.packing_list_generator, "正在生成打包清单..."),
            ("🍽️ 美食文化", food_culture_recommender.food_culture_recommender, "正在获取美食文化信息..."),
        ]
        
        # 渲染功能按钮
        for idx, (button_text, agent_func, spinner_text) in enumerate(agent_buttons):
            with [col_btn1, col_btn2, col_btn3, col_btn4, col_btn5][idx]:
                if st.button(button_text, use_container_width=True):
                    with st.spinner(spinner_text):
                        try:
                            result = agent_func(st.session_state.state)
                            st.session_state.state.update(result)
                            if result.get("warning"):
                                st.warning(f"⚠️ {result['warning']}")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ 执行失败: {str(e)}")

        # 显示所有智能体输出
        if st.session_state.state.get("activity_suggestions"):
            with st.expander("🎯 活动建议", expanded=False):
                st.markdown(st.session_state.state["activity_suggestions"])

        if st.session_state.state.get("useful_links"):
            with st.expander("🔗 有用链接", expanded=False):
                for link in st.session_state.state["useful_links"]:
                    st.markdown(f"- [{link['title']}]({link['link']})")

        if st.session_state.state.get("weather_forecast"):
            with st.expander("🌤️ 天气预报", expanded=False):
                st.markdown(st.session_state.state["weather_forecast"])

        if st.session_state.state.get("packing_list"):
            with st.expander("🎒 打包清单", expanded=False):
                st.markdown(st.session_state.state["packing_list"])

        if st.session_state.state.get("food_culture_info"):
            with st.expander("🍽️ 美食与文化", expanded=False):
                st.markdown(st.session_state.state["food_culture_info"])

        # 导出PDF按钮
        st.markdown("---")
        if st.button("📄 导出为PDF", use_container_width=True):
            with st.spinner("正在生成PDF..."):
                try:
                    pdf_path = export_to_pdf(st.session_state.state["itinerary"])
                    if pdf_path:
                        with open(pdf_path, "rb") as f:
                            st.download_button(
                                "⬇️ 下载行程PDF",
                                f,
                                file_name="travel_itinerary.pdf",
                                mime="application/pdf",
                                use_container_width=True
                            )
                        st.success("✅ PDF生成成功！")
                except Exception as e:
                    st.error(f"❌ PDF生成失败: {str(e)}")

    with col_chat:
        st.markdown("### 💬 行程咨询")
        st.markdown("*您可以询问关于行程的任何问题*")
        
        # 显示聊天历史
        for chat in st.session_state.state["chat_history"]:
            with st.chat_message("user"):
                st.markdown(chat["question"])
            with st.chat_message("assistant"):
                st.markdown(chat["response"])

        # 聊天输入
        if user_input := st.chat_input("请输入您的问题..."):
            st.session_state.state["user_question"] = user_input
            with st.spinner("正在思考..."):
                try:
                    result = chat_agent.chat_node(st.session_state.state)
                    st.session_state.state.update(result)
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ 处理问题时出错: {str(e)}")
else:
    st.info("👆 请填写上方表单并生成行程以开始使用。")