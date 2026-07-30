import streamlit as st
import numpy as np
from PIL import Image

# Pengaturan halaman agar lebih pas di HP
st.set_page_config(page_title="Domino AI", layout="centered")

st.title("AI Domino Assistant 🎯")
st.write("Arahkan kamera ke meja domino!")

# PERBAIKAN: Menambahkan key="kamera_domino" dan membungkusnya agar tidak bentrok di DOM
foto = st.camera_input("Ambil Gambar", key="kamera_domino")

if foto is not None:
    try:
        # Membaca gambar dari kamera
        image = Image.open(foto)
        
        # Menampilkan gambar dengan aman
        st.image(image, caption="Gambar yang ditangkap", use_column_width=True)
        st.success("Kamera berhasil membaca gambar! (Logika AI siap dimasukkan)")
    except Exception as e:
        st.error("Terjadi kesalahan saat memproses gambar.")