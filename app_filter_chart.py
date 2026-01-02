# app_filter_chart.py
import streamlit as st
import pandas as pd
import altair as alt

st.title("이슈 조회 수 대시보드 (필터 + 차트)")

df = pd.DataFrame({
    "hour": [0, 3, 6, 9, 12, 15, 18, 21],
    "views": [80, 60, 90, 120, 340, 560, 430, 290]
})

min_h, max_h = st.slider(
    "시간 범위 선택",
    0, 23,
    (9, 21),
    step=1
)

filtered = df[(df["hour"] >= min_h) & (df["hour"] <= max_h)]
st.dataframe(filtered)

chart = (
    alt.Chart(filtered)
    .mark_line(point=True)
    .encode(
        x=alt.X("hour:Q", title="시간"),
        y=alt.Y("views:Q", title="조회 수"),
        tooltip=["hour", "views"]
    )
    .properties(title="선택 시간대 조회 수")
)

st.altair_chart(chart, use_container_width=True)
