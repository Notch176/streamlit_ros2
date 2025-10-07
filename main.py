import streamlit as st
from datetime import date

st.set_page_config(page_title="บอกรักแตง 💖", page_icon="💘", layout="centered")

if "loved" not in st.session_state:
    st.session_state.loved = False

def click_love():
    st.session_state.loved = True

if not st.session_state.loved:
    st.title("💖 ถึงคนที่เค้ารัก... แตง 💖")
    if st.button("คลิกถ้าคุณก็รักเค้า 💌", on_click=click_love):
        pass

else:
    # เปลี่ยนพื้นหลัง
    st.markdown(
        """
        <style>
        body {
            background: linear-gradient(135deg, #f6d365 0%, #fda085 100%);
            color: #800020;
            transition: background 1s ease;
        }
        .heart {
            position: fixed;
            width: 50px;
            height: 50px;
            background: #e91e63;
            clip-path: polygon(
                50% 0%, 61% 7%, 68% 15%, 75% 27%, 75% 40%, 
                75% 53%, 68% 67%, 57% 78%, 50% 87%, 43% 78%, 
                32% 67%, 25% 53%, 25% 40%, 25% 27%, 32% 15%, 39% 7%
            );
            animation: floatUp 4s linear infinite;
            opacity: 0.7;
        }
        @keyframes floatUp {
            0% {transform: translateY(0);}
            100% {transform: translateY(-300px); opacity: 0;}
        }
        </style>
        """, unsafe_allow_html=True
    )
    # หัวใจลอยขึ้น
    for i in range(10):
        left = f"{10 * i + 5}%"
        delay = f"{i * 0.4}s"
        st.markdown(f"""
            <div class="heart" style="left:{left}; animation-delay: {delay};"></div>
        """, unsafe_allow_html=True)

    # แสดงข้อความตอนกดแล้วเท่านั้น
    st.title("💖 ถึงคนที่เค้ารัก... แตง 💖")
    st.markdown("## 🌹 มีอะไรอยากบอก... 🌹")
    st.markdown(
        """
        <div style='text-align: center; font-size: 24px; color: #e91e63;'>
            รักแตงที่สุดในโลกเลยนะ 💕<br>
            ขอบคุณที่อยู่ข้างกันเสมอ 🥺<br>
            ขอให้เราอยู่ด้วยกันไปนาน ๆ แบบนี้นะ 😘
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("คลิกถ้าคุณก็รักเค้า 💌"):
        st.balloons()
        st.success("เย้~ รักกัน ๆ 💑")

    start_date = date(2024, 2, 14)
    days = (date.today() - start_date).days
    st.markdown(f"เราอยู่ด้วยกันมาแล้ว **{days} วัน** แล้วนะ 💞")

    audio_path = r"C:\Users\User11\Downloads\ของขวญตนป - AISXXN x TANTHAM ft.LIL CHEY (Official MV).mp3"
    try:
        with open(audio_path, "rb") as audio_file:
            audio_bytes = audio_file.read()
            st.audio(audio_bytes, format="audio/mp3")
    except FileNotFoundError:
        st.error("ไม่พบไฟล์เพลง 😢 กรุณาเช็กว่าชื่อไฟล์และตำแหน่งถูกต้องหรือยัง")

    st.markdown("---")
    st.caption("สร้างด้วยความรัก ❤️ จากคนรักของแตง")
