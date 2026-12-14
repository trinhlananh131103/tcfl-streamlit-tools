import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="TCFL 數位備課工作站 (Streamlit)",
    page_icon="🀄",
    layout="wide",
)

st.title("🀄 華語數位備課工作站 — Python 工具組")
st.caption("整合生詞與語法簡報提示詞、視覺表徵、教材等級比對、資訊差工作單與 L2 華語互動教學工具")

tools = [
    "1. 生詞簡報製作提示詞生成器",
    "2. 語法點簡報製作提示詞生成器",
    "3. 生詞示意表徵圖 / 影片生成器",
    "4. 教材比對資料庫 (或國教院等級比對連結)",
    "5. Information Gap (資訊差) 工作單產生器",
    "6. 華語聲調與鼻韻母聽辨口說練習器",
    "7. 漢字部件拆解與偏誤診斷小幫手",
    "8. 課堂情境角色扮演與互動計時器",
]

raw_tool = str(st.query_params.get("tool", "")).strip().lower()
default_idx = 0

if raw_tool.isdigit():
    idx = int(raw_tool) - 1
    if 0 <= idx < len(tools):
        default_idx = idx
elif raw_tool:
    for i, name in enumerate(tools):
        if raw_tool in name.lower():
            default_idx = i
            break

tool = st.sidebar.selectbox("選擇教學工具", tools, index=default_idx)

# 1. 生詞簡報製作提示詞生成器
if tool == tools[0]:
    st.header(tools[0])
    vocab_list = st.text_area(
        "輸入本課生詞（每行一個詞，或用逗號／頓號分隔）",
        "習慣、環境、文化、體驗、聊天",
        height=110,
    )
    level = st.selectbox("學習者程度", ["TOCFL 入門/基礎", "TOCFL 進階", "TOCFL 高階"])
    slide_style = st.radio(
        "簡報風格",
        ["課堂精簡版（6–8頁）", "互動練習版（含例句與填空）"],
        horizontal=True,
    )

    if st.button("生成生詞簡報提示詞"):
        cleaned = [
            w.strip()
            for line in vocab_list.splitlines()
            for w in line.replace("，", ",").replace("、", ",").split(",")
            if w.strip()
        ]
        if cleaned:
            prompt = f"""請為對外華語（TCFL）教師設計一份「{level}」生詞教學簡報提示詞。
風格需求：{slide_style}
目標生詞：{", ".join(cleaned)}

請為每個生詞規劃：
1. 詞性、注音／拼音與核心語義說明（符合 {level} 程度）
2. 貼近日常生活的自然例句（附中文與英文/越文對照提示）
3. 簡短課堂互動問答或替換練習設計，並標註適合搭配的視覺畫面建議。"""
            st.success("已產生生詞簡報提示詞，可直接複製貼到 AI 工具使用：")
            st.code(prompt, language="text")
        else:
            st.warning("請先輸入至少一個生詞。")

# 2. 語法點簡報製作提示詞生成器
elif tool == tools[1]:
    st.header(tools[1])
    grammar_point = st.text_input("輸入目標語法點／句型", "把＋受詞＋動詞＋補語")
    target_level = st.selectbox("適用階段", ["初級", "中級", "高級"])
    common_mistake = st.text_input("常見偏誤提醒（選填）", "動詞後缺少結果補語、趨向補語或處所詞")

    if st.button("生成語法點簡報提示詞"):
        if grammar_point.strip():
            prompt = f"""請為對外華語教師生成一份「{grammar_point.strip()}」（{target_level}）語法教學簡報提示詞。
常見偏誤提醒：{common_mistake.strip() or "無特別指定"}

請依序規劃簡報大綱：
1. 情境導入：用 1–2 個生活情境引出「{grammar_point.strip()}」的使用時機
2. 句型結構與語用限制：清楚呈現主詞、詞彙與補語搭配規則
3. 正誤對比（✓ / ✗）：
