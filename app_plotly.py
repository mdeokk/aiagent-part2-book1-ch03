# app_plotly.py
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("이슈 데이터 시각화 (Plotly)")

df = pd.DataFrame({
    "hour": [9, 12, 15, 18, 21],
    "views": [120, 340, 560, 430, 290]
})

st.dataframe(df)

fig = px.line(
    df,
    x="hour",
    y="views",
    markers=True,
    title="시간대별 기사 조회 수"
)

st.plotly_chart(fig, use_container_width=True)
