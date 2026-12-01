import pandas as pd
import streamlit as st

st.set_page_config(page_title="InsightX", layout="centered")

st.title("InsightX")
st.caption("AI 数据分析助手 · 环境测试页")

df = pd.DataFrame({"品类": ["A", "B", "C"], "销售额": [120, 340, 210]})
st.write("如果你能看到下面的表格，说明 Pandas 和 Streamlit 都正常：")
st.dataframe(df, use_container_width=True) 
