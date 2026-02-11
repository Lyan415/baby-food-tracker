import streamlit as st
from utils.image_processor import BABY_BIRTHDAY, calculate_age
import datetime

st.set_page_config(
    page_title="洸洸 & 洺洺的副食品紀錄器",
    page_icon="👶",
    layout="centered"
)

st.title("👶 洸洸 & 洺洺的副食品紀錄器 👶")

# Calculate current age
today = datetime.date.today()
age_str = calculate_age(today)

st.subheader(f"今天雙寶已經 {age_str} 囉！")

st.markdown("""
歡迎來到副食品紀錄器！
這裡可以幫你：
1. 紀錄寶寶試吃新食材的反應。
2. 自動生成拍立得風格的紀錄照片，方便分享到社群或保存。
""")

st.info("👈 請點擊左側選單的 **「紀錄與製作」** 開始使用！")

if st.button("開始紀錄"):
    st.switch_page("pages/1_📝_紀錄與製作.py")
