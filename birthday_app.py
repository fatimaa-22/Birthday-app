import streamlit as st
from PIL import Image
import base64
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="💙 Heartfelt Birthday Wish", layout="centered")

# ---------------- THEME (Blue CSS) ----------------
page_style = """
<style>
body {
    background: linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%);
    color: #002b5b;
    font-family: 'Poppins', sans-serif;
}
h1, h2, h3 {
    text-align: center;
    color: #004aad;
}
.stButton>button {
    background-color: #007bff;
    color: white;
    border-radius: 12px;
    font-size: 18px;
    padding: 10px 24px;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background-color: #0056b3;
}
.wish-box {
    text-align: center;
    background: rgba(255,255,255,0.9);
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    margin-top: 20px;
}
.ribbons {
    width: 100%;
    text-align: center;
    font-size: 30px;
    animation: float 3s ease-in-out infinite;
}
@keyframes float {
  0% { transform: translateY(0px);}
  50% { transform: translateY(-10px);}
  100% { transform: translateY(0px);}
}
</style>
"""
st.markdown(page_style, unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<h1>💙 Heartfelt Birthday Wisher 💙</h1>", unsafe_allow_html=True)
st.write("---")

# ---------------- FIXED FILE PATHS ----------------
# Place your photo and audio file in same folder as this Python file
IMAGE_PATH = "friend1.jpg"     # <-- apni image ka naam likho yahan
AUDIO_PATH = "birthday.mp3.mp3"     # <-- apna song ka naam likho yahan

# ---------------- NAME INPUT ----------------
name = st.text_input("🎁 Enter your name to open your special birthday surprise 🎉")

if st.button("💫 Show My Birthday Wish!"):
    if not name:
        st.warning("Please enter your name first 😊")
    else:
        st.balloons()
        time.sleep(1)

        st.markdown("<div class='ribbons'>🎉 🎊 🎈 🎀 🎁 🎊 🎉</div>", unsafe_allow_html=True)
        
        # ✅ ✅ ✅ COLOURFUL HEARTFELT MESSAGE HEADING ✅ ✅ ✅
        colorful_heading = """
        <h2 style="
            background: linear-gradient(90deg, #ff4b4b, #ffa447, #ffe347, #7aff7a, #7ad7ff, #b47aff);
            -webkit-background-clip: text;
            color: transparent;
            font-size: 38px;
            font-weight: 900;
            text-align: center;
            margin-bottom: 20px;
        ">
        HEARTFELT MESSAGE
        </h2>
        """
        st.markdown(colorful_heading, unsafe_allow_html=True)


        # --- HEARTFELT MESSAGE CONTENT---
        wish_html = f"""
        <div class='wish-box'>
            <h2>Happy Birthday, <span style='color:#007bff'>{name}</span>! 🎂</h2>
            <p style='font-size:18px;'>
            <p style='font-size:18px;'>
            🎉 Happy Birthday Baba! 🎂❤
            Aaj ka din sirf aapka hai, aur main chahti hoon ke aap jahan bhi ho,muskurahat😊aapke chehre se kabhi kam na ho.
            Baba, you are the kind of person jinke saaye mein har dar door hota hai🌙,jinki baat se dil ko sukoon milta hai💗,aur jinki duaein humesha raasta roshan karti hain✨.
            </p>
            <p style='font-size:18px;'>
            Allah aapko lambi zindagi, sehat, aur bohot saara sakoon de🤲💛.
            Stay happy,stay blessed, Baba… aapki muskurahat hi meri khushi hai😊🌟Love you so much Baba❤🎉🌹
            </p>
            <p style='font-size:18px;'>
             Happy Birthday once again, Baba.🎂💙
            May this year be kinder, brighter🌟,and full of blessings for you🤲.You deserve the best of everything.🌹🎁
            </p>
            <h3 style='color:#0056b3;'>Happy Birthday, BABA 💗💫</h3>
        </div>
        """
        st.markdown(wish_html, unsafe_allow_html=True)

        # --- SHOW PHOTO ---
        try:
            img = Image.open(IMAGE_PATH)
            st.image(img, caption="💌 From Your Daugther", use_column_width=True)
        except:
            st.warning("⚠️ Image not found! Please make sure your_image.jpg is in the same folder.")

        # --- AUTO PLAY AUDIO ---
        try:
            with open(AUDIO_PATH, "rb") as f:
                audio_bytes = f.read()
            b64 = base64.b64encode(audio_bytes).decode()
            st.markdown(
                f"""
                <audio autoplay controls>
                <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
                </audio>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("<p style='text-align:center; color:gray;'>🎵 Your birthday song is playing automatically 🎵</p>", unsafe_allow_html=True)
        except:
            st.info("No audio file found 🎶 Please check your_audio.mp3 is in the same folder.")

        # --- CELEBRATION EMOJIS ---
        st.markdown(
            "<div style='text-align:center; font-size:28px; margin-top:25px;'>🎉🎊🎂🎁🎈🎀🎈🎁🎂🎊🎉</div>",
            unsafe_allow_html=True
        )

        st.success("💙 Hope this made your special day truly unforgettable 💙")

# ---------------- FOOTER ----------------
st.markdown(
    "<p style='text-align:center; color:gray;'>Made with 💙 using Streamlit • Share smiles, share love!</p>",
    unsafe_allow_html=True
)
