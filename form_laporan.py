import streamlit as st
from datetime import datetime
from database import simpan_laporan

def _buat_form(jenis, key_form, label_nama, label_lokasi, label_tanggal, label_keterangan, status_awal, pesan_sukses):
    with st.form(key_form):
        nama = st.text_input(label_nama)
        kontak = st.text_input("Nomor WhatsApp / Kontak")
        barang = st.text_input("Nama Barang")
        lokasi = st.text_input(label_lokasi)
        tanggal = st.date_input(label_tanggal)
        keterangan = st.text_area(label_keterangan)

        submit = st.form_submit_button("Kirim Laporan")

        if submit:
            if nama and kontak and barang and lokasi:
                id_laporan = datetime.now().strftime("%Y%m%d%H%M%S")
                data_baru = {
                    "id": id_laporan,
                    "jenis": jenis,
                    "nama": nama,
                    "kontak": kontak,
                    "barang": barang,
                    "lokasi": lokasi,
                    "tanggal": str(tanggal),
                    "keterangan": keterangan,
                    "status": status_awal
                }
                simpan_laporan(data_baru)
                st.success(pesan_sukses)
            else:
                st.warning("Nama, kontak, nama barang, dan lokasi wajib diisi.")

def tampilkan_form_hilang():
    st.header("📝 Laporan Barang Hilang")
    _buat_form(
        jenis="Hilang",
        key_form="form_hilang",
        label_nama="Nama Pelapor",
        label_lokasi="Lokasi Terakhir",
        label_tanggal="Tanggal Kehilangan",
        label_keterangan="Keterangan Barang",
        status_awal="Belum Ditemukan",
        pesan_sukses="Laporan barang hilang berhasil disimpan ke database!"
    )

def tampilkan_form_temuan():
    st.header("📦 Laporan Barang Temuan")
    _buat_form(
        jenis="Temuan",
        key_form="form_temuan",
        label_nama="Nama Penemu",
        label_lokasi="Lokasi Ditemukan",
        label_tanggal="Tanggal Ditemukan",
        label_keterangan="Ciri-ciri Barang",
        status_awal="Belum Diambil",
        pesan_sukses="Laporan barang temuan berhasil disimpan ke database!"
    )