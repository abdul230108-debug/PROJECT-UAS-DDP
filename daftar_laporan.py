import streamlit as st
from database import muat_laporan, ubah_status_laporan

def tampilkan_daftar_laporan():
    st.header("📋 Daftar Barang Hilang dan Temuan")
    
    daftar_data = muat_laporan()

    if not daftar_data:
        st.info("Belum ada laporan barang.")
        return

    # --- Fitur Pencarian & Filter ---
    kolom1, kolom2, kolom3 = st.columns(3)
    with kolom1:
        kata_kunci = st.text_input("🔍 Cari Nama Barang / Lokasi")
    with kolom2:
        filter_jenis = st.selectbox("Filter Jenis", ["Semua", "Hilang", "Temuan"])
    with kolom3:
        filter_status = st.selectbox("Filter Status", ["Semua", "Aktif (Belum Selesai)", "Sudah Selesai"])

    # --- Menyaring Data ---
    hasil_filter = []
    for data in daftar_data:
        cocok_cari = kata_kunci.lower() in data["barang"].lower() or kata_kunci.lower() in data["lokasi"].lower()
        cocok_jenis = (filter_jenis == "Semua") or (data["jenis"] == filter_jenis)
        
        if filter_status == "Semua":
            cocok_status = True
        elif filter_status == "Aktif (Belum Selesai)":
            cocok_status = data["status"] != "Sudah Selesai"
        else:
            cocok_status = data["status"] == "Sudah Selesai"

        if cocok_cari and cocok_jenis and cocok_status:
            hasil_filter.append(data)

    if not hasil_filter:
        st.warning("Tidak ada laporan yang cocok dengan pencarian/filter.")
        return

    # --- Menampilkan Hasil ---
    for i, data in enumerate(hasil_filter, 1):
        label_judul = f"{i}. {data['barang']} - {data['jenis']} [{data['status']}]"
        with st.expander(label_judul):
            st.write("**Nama Pelapor/Penemu:**", data["nama"])
            st.write("**Kontak (WA):**", data["kontak"])
            st.write("**Jenis Laporan:**", data["jenis"])
            st.write("**Barang:**", data["barang"])
            st.write("**Lokasi:**", data["lokasi"])
            st.write("**Tanggal:**", data["tanggal"])
            st.write("**Keterangan:**", data["keterangan"])
            st.write("**Status:**", data["status"])

            if data["status"] != "Sudah Selesai":
                if st.button("✅ Tandai Sudah Selesai / Kembali", key=f"btn_{data['id']}"):
                    ubah_status_laporan(data["id"], "Sudah Selesai")
                    st.rerun()