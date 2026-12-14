import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="TCFL 數位備課工作站 (Streamlit)",
    page_icon="🀄",
    layout="wide",
)

st.title("🀄 華語數位備課工作站 — Python 工具組")
st.caption("整合教材等級比對、資訊差工作單、聽說讀寫與互動教學小工具")
tools = [
    "1. 生詞等級與詞頻檢核器",
    "2. 資訊差 (Information Gap) 工作單產生器",
    "3. 聽力／朗讀練習題庫產生器",
    "4. 語法句型造句與偏誤診斷助手",
    "5. 課堂互動分組與計時器",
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
if tool == "1. 生詞等級與詞頻檢核器":
    st.header("1. 生詞等級與詞頻檢核器")
    raw_words = st.text_area(
        "輸入生詞清單（每行一個詞，或用逗號／頓號分隔）",
        "準備、習慣、環境、文化、體驗、聊天",
        height=120,
    )
    default_level = st.selectbox("預設參考程度", ["TOCFL 入門/基礎", "TOCFL 進階", "TOCFL 高階"])
    if st.button("分析生詞表"):
        tokens = [
            w.strip()
            for line in raw_words.splitlines()
            for w in line.replace("，", ",").replace("、", ",").split(",")
            if w.strip()
        ]
        if tokens:
            df = pd.DataFrame({
                "序號": range(1, len(tokens) + 1),
                "生詞": tokens,
                "字數": [len(w) for w in tokens],
                "建議標註級別": [default_level] * len(tokens),
                "備課提醒": ["可搭配例句與情境圖片教學" for _ in tokens],
            })
            st.dataframe(df, use_container_width=True)
            st.download_button(
                "下載生詞表 CSV",
                df.to_csv(index=False).encode("utf-8-sig"),
                file_name="tcfl_vocab_list.csv",
                mime="text/csv",
            )
        else:
            st.warning("請先輸入至少一個生詞。")

elif tool == "2. 資訊差（Information Gap）工作單產生器":
    st.header("2. 資訊差（Information Gap）工作單產生器")
    topic = st.text_input("活動主題", "週末行程規劃與交通方式")
    col1, col2 = st.columns(2)
    with col1:
        a_info = st.text_area(
            "學生 A 擁有的資訊",
            "• 週六上午 10:00 有電影票\n• 下午想去老街吃小吃\n• 不知道捷運怎麼搭",
            height=130,
        )
    with col2:
        b_info = st.text_area(
            "學生 B 擁有的資訊",
            "• 週六下午有社團活動\n• 知道去老街最快的捷運線\n• 週日下午有空",
            height=130,
        )
    target_grammar = st.text_input("目標句型／語法點", "……的時候、如果……就……、一邊……一邊……")
    if st.button("產生雙人工作單"):
        sheet = f"""# 雙人資訊差活動：{topic}
**目標語法／句型：** {target_grammar}

## 學生 A 工作單
{a_info}
👉 請向學生 B 提問並協調出雙方都能參加的時間與路線。

## 學生 B 工作單
{b_info}
👉 請回答學生 A 的問題，並與學生 A 討論出可行的計畫。
"""
        st.markdown(sheet)
        st.download_button(
            "下載工作單 (.md)",
            sheet.encode("utf-8-sig"),
            file_name="info_gap_worksheet.md",
            mime="text/markdown",
        )

elif tool == "3. 聽力／朗讀練習題庫產生器":
    st.header("3. 聽力／朗讀練習題庫產生器")
    script = st.text_area(
        "貼上課文或聽力逐字稿",
        "小美每天早上七點起床，喝一杯溫開水後就去公園跑步。她覺得運動讓她整天精神都很好。",
        height=130,
    )
    q_count = st.slider("出題數量", 1, 5, 3)
    if st.button("生成理解練習題"):
        sentences = [s.strip() for s in script.replace("。", "。|").replace("？", "？|").replace("！", "！|").split("|") if s.strip()]
        st.subheader("教師朗讀稿")
        st.info(script)
        st.subheader("理解檢核題目")
        for i in range(q_count):
            ref = sentences[i % len(sentences)] if sentences else script
            st.markdown(f"**第 {i+1} 題：** 根據內容，下列哪一項最符合？（參考句段：*{ref}*）")
            st.radio(
                f"選擇題 {i+1}",
                ["A. 符合內容描述", "B. 與內容相反", "C. 內容未提及"],
                key=f"q_{i}",
                horizontal=True,
            )

elif tool == "4. 語法句型造句與偏誤診斷助手":
    st.header("4. 語法句型造句與偏誤診斷助手")
    pattern = st.text_input("目標語法結構", "把 + 受詞 + 動詞 + 補語")
    student_sent = st.text_input("學生造句／偏誤句", "我把書放在桌子上了。")
    error_note = st.text_area("偏誤觀察／教學重點", "注意「把」字句的動詞後通常需要趨向補語、結果補語或處所詞。")
    if st.button("產生回饋與示範"):
        st.success(f"目標結構：{pattern}")
        st.write(f"**學生句子：** {student_sent}")
        st.write(f"**教學提示：** {error_note}")
        st.markdown("**建議補充例句：**\n- 請你把作業交給老師。\n- 他把門關上了。")

elif tool == "5. 課堂互動分組與計時器":
    st.header("5. 課堂互動分組與計時器")
    names_raw = st.text_area(
        "輸入學生名單（每行一位）",
        "王小明\n林佳穎\n陳冠宇\n張雅婷\n李建志\n黃詩涵",
        height=130,
    )
    group_size = st.number_input("每組人數", min_value=2, max_value=10, value=2)
    if st.button("自動分組"):
        students = [s.strip() for s in names_raw.splitlines() if s.strip()]
        if len(students) < 2:
            st.warning("請至少輸入 2 位學生。")
        else:
            for idx in range(0, len(students), int(group_size)):
                grp = students[idx : idx + int(group_size)]
                st.write(f"**第 {idx // int(group_size) + 1} 組：** " + "、".join(grp))
