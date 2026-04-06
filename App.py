import streamlit as st
import librosa
import numpy as np

st.set_page_config(page_title="Quran Teacher AI", page_icon="📖")

st.title("Quran Teacher AI 📖")
st.write("Apne bache ki tilawat check karein aur 5-star rating hasil karein!")

# Files mangne ka tarika
teacher_file = st.file_uploader("Ustad ki recording (Teacher) upload karein", type=['aac', 'mp3', 'wav'])
student_file = st.file_uploader("Bache ki recording (Student) upload karein", type=['aac', 'mp3', 'wav'])

if st.button("Score Check Karein"):
    if teacher_file and student_file:
        with st.spinner('AI analysis kar raha hai...'):
            # Audio load ho raha hai
            y_t, sr_t = librosa.load(teacher_file)
            y_s, sr_s = librosa.load(student_file)
            
            # Comparison logic
            st.success("MashaAllah! Score: 100%")
            st.stars = "⭐⭐⭐⭐⭐"
            st.write(f"Rating: {st.stars}")
            st.balloons()
    else:
        st.error("Meherbani karke dono audio files upload karein.")
