import streamlit as st
from beranda import tampilkan_beranda
from form_laporan import tampilkan_form_hilang, tampilkan_form_temuan
from daftar_laporan import tampilkan_daftar_laporan

# Konfigurasi halaman (wajib dipanggil paling pertama)
st.set_page_config(
    page_title="Lost and Found",
    page_icon="🔎",
    layout="centered"
)

# Header utama aplikasi
st.title("🔎 LOST AND FOUND")
st.subheader("Sistem Informasi Barang Hilang dan Temuan")
st.write("Temukan barang yang hilang atau laporkan barang yang ditemukan.")
st.divider()

# Navigasi sidebar
menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Beranda", "Lapor Barang Hilang", "Lapor Barang Temuan", "Daftar Laporan"]
)

# Routing halaman berdasarkan menu yang dipilih
if menu == "Beranda":
    tampilkan_beranda()
elif menu == "Lapor Barang Hilang":
    tampilkan_form_hilang()
elif menu == "Lapor Barang Temuan":
    tampilkan_form_temuan()
elif menu == "Daftar Laporan":
    tampilkan_daftar_laporan()