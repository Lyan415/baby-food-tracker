import streamlit as st
import datetime
from PIL import Image
from utils.image_processor import calculate_age, create_polaroid
import io

st.set_page_config(page_title="紀錄與製作", page_icon="📝")

st.title("📝 副食品紀錄與製作")

# --- 1. 基礎資訊 ---
st.header("1. 基礎資訊")
col1, col2 = st.columns(2)
with col1:
    record_date = st.date_input("日期", datetime.date.today())
with col2:
    record_time = st.time_input("時間", datetime.datetime.now().time())

food_name = st.text_input("食材名稱", placeholder="例如：十倍粥、胡蘿蔔泥")
food_photo = st.file_uploader("上傳食材原本的照片", type=["jpg", "jpeg", "png"])

# --- 2. 洸洸的試吃區 ---
st.header("2. 洸洸 (哥哥) 覺得如何？")
guang_reaction = st.selectbox(
    "洸洸的喜好度",
    ["😋 超愛", "😐 普通", "🤢 不喜歡", "😭 過敏拒吃"],
    key="guang_reaction"
)
guang_photo = st.file_uploader("上傳洸洸試吃的照片", type=["jpg", "jpeg", "png"], key="guang_photo")

# --- 3. 洺洺的試吃區 ---
st.header("3. 洺洺 (弟弟) 覺得如何？")
ming_reaction = st.selectbox(
    "洺洺的喜好度",
    ["😋 超愛", "😐 普通", "🤢 不喜歡", "😭 過敏拒吃"],
    key="ming_reaction"
)
ming_photo = st.file_uploader("上傳洺洺試吃的照片", type=["jpg", "jpeg", "png"], key="ming_photo")

# --- 4. 核心功能：拍立得產生器 ---
st.divider()
st.header("4. 生成拍立得")

if st.button("✨ 生成拍立得 ✨", type="primary"):
    # Check if necessary data is present
    if not food_name:
        st.error("請輸入食材名稱！")
    else:
        with st.spinner("正在製作拍立得..."):
            try:
                # Calculate age for the specific record date
                age_text = calculate_age(record_date)
                
                # --- Generate Image A (Food) ---
                if food_photo:
                    st.subheader("🥕 食材拍立得")
                    food_img = Image.open(food_photo)
                    # Text: Date + Food Name
                    # Format date as YYYY/MM/DD
                    date_str = record_date.strftime("%Y/%m/%d")
                    text_lines_a = [f"{date_str}", f"{food_name}"]
                    
                    polaroid_a = create_polaroid(food_img, text_lines_a)
                    st.image(polaroid_a, caption="食材拍立得", use_container_width=True)
                    
                    # Convert to bytes for download
                    buf_a = io.BytesIO()
                    polaroid_a.save(buf_a, format="PNG")
                    st.download_button(
                        label="下載食材拍立得",
                        data=buf_a.getvalue(),
                        file_name=f"food_{record_date}_{food_name}.png",
                        mime="image/png"
                    )
                else:
                    st.warning("未上傳食材照片，跳過食材拍立得生成。")

                # --- Generate Image B (Guang Guang) ---
                if guang_photo:
                    st.subheader("👦 洸洸拍立得")
                    guang_img = Image.open(guang_photo)
                    # Text: Guang Guang (Age) - Food - Reaction
                    # Split into two lines if too long?
                    # Let's try one line first or split logic
                    # "洸洸 (X個月Y天)\n[食材] [喜好]"
                    text_lines_b = [
                        f"洸洸 ({age_text})",
                        f"{food_name} - {guang_reaction}"
                    ]
                    
                    polaroid_b = create_polaroid(guang_img, text_lines_b)
                    st.image(polaroid_b, caption="洸洸拍立得", use_container_width=True)
                    
                    buf_b = io.BytesIO()
                    polaroid_b.save(buf_b, format="PNG")
                    st.download_button(
                        label="下載洸洸拍立得",
                        data=buf_b.getvalue(),
                        file_name=f"guang_{record_date}_{food_name}.png",
                        mime="image/png"
                    )
                else:
                    st.warning("未上傳洸洸照片，跳過洸洸拍立得生成。")

                # --- Generate Image C (Ming Ming) ---
                if ming_photo:
                    st.subheader("👶 洺洺拍立得")
                    ming_img = Image.open(ming_photo)
                    # Text: Ming Ming (Age) - Food - Reaction
                    text_lines_c = [
                        f"洺洺 ({age_text})",
                        f"{food_name} - {ming_reaction}"
                    ]
                    
                    polaroid_c = create_polaroid(ming_img, text_lines_c)
                    st.image(polaroid_c, caption="洺洺拍立得", use_container_width=True)
                    
                    buf_c = io.BytesIO()
                    polaroid_c.save(buf_c, format="PNG")
                    st.download_button(
                        label="下載洺洺拍立得",
                        data=buf_c.getvalue(),
                        file_name=f"ming_{record_date}_{food_name}.png",
                        mime="image/png"
                    )
                else:
                    st.warning("未上傳洺洺照片，跳過洺洺拍立得生成。")
                    
            except Exception as e:
                st.error(f"生成失敗：{e}")
                # Print stack trace in console for debugging
                import traceback
                traceback.print_exc()
