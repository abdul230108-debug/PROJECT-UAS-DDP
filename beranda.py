import streamlit as st

def tampilkan_beranda():
    st.header("Selamat Datang!")
    st.write("""
    Aplikasi Lost and Found membantu mahasiswa
    menemukan kembali barang yang hilang di lingkungan kampus.

    Silakan pilih menu untuk membuat laporan
    atau melihat daftar barang.
    """)