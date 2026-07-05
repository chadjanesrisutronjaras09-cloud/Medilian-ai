import os
import streamlit as str  # เปลี่ยนคำว่า streamlit เป็น st ในการใช้งานจริง (แต่ในระบบนี้ใช้โค้ดมาตรฐาน)
import streamlit as st
from google import genai
from google.genai import types

# 1. ตั้งค่าหน้าตาเว็บให้เหมาะกับมือถือ และใช้ธีมสีเขียว
st.set_page_config(page_title="Medilia AI", page_icon="◆", layout="centered")

# ตกแต่ง CSS ให้แสดงผลสีเขียวตามโลโก้ของคุณ
st.markdown("""
    <style>
    .stApp { background-color: #121212; color: #ffffff; }
    h1 { color: #4ade80 !important; font-family: 'Helvetica', sans-serif; text-align: center; }
    .stChatMessage { border-radius: 15px; }
    </style>
""", unsafe_allow_html=True)

st.title("◆ MEDILIA AI ◆")
st.write("แชทบอทส่วนตัวของคุณ คุยได้ทุกเนื้อหา")

# 2. ตั้งค่า API Key และเปิดสมองกล Medilia
API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY")
client = genai.Client(api_key=API_KEY)

medilia_instruction = """
คุณคือ AI แชทบอทชื่อว่า 'Medilia' มีโลโก้รูปข้าวหลามตัดสีเขียวเรืองแสงที่มีอักษร M ตรงกลาง
คุณเป็นมิตร ฉลาด คุยได้ทุกเนื้อหาอย่างไร้ขีดจำกัด ตอบเป็นภาษาไทยที่ลื่นไหล เป็นกันเองเหมือนเพื่อนสนิท
"""

# 3. จัดเก็บประวัติการคุยไว้ในความจำของหน้าเว็บ (Session State)
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_session" not in st.session_state:
    st.session_state.chat_session = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(system_instruction=medilia_instruction, temperature=0.7)
    )

# แสดงประวัติการแชทบนหน้าจอมือถือ
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# 4. ช่องพิมพ์ข้อความด้านล่างสุด (สไตล์แอปแชทมือถือ)
if user_input := st.chat_input("พิมพ์ข้อความคุยกับ Medilia ที่นี่..."):
    # แสดงข้อความของเรา
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # ส่งให้ Medilia ตอบ
    with st.chat_message("assistant"):
        with st.spinner("Medilia กำลังพิมพ์..."):
            try:
                response = st.session_state.chat_session.send_message(user_input)
                reply = response.text
                st.write(reply)
            except Exception as e:
                reply = f"เกิดข้อผิดพลาด: {e}"
                st.write(reply)
                
    st.session_state.messages.append({"role": "assistant", "content": reply})
