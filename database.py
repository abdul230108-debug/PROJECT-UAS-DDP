import streamlit as st
import pandas as pd
from streamlit_gsheets import GSheetsConnection

# Urutan nama kolom harus sama persis dengan baris 1 di Google Sheets kamu
KOLOM = ["id", "jenis", "nama", "kontak", "barang", "lokasi", "tanggal", "keterangan", "status"]

def _koneksi():
    """Membuka koneksi ke Google Sheets menggunakan pengaturan di Secrets."""
    return st.connection("gsheets", type=GSheetsConnection)

def muat_laporan():
    """Mengambil seluruh baris laporan dari Google Sheets."""
    conn = _koneksi()
    # ttl=0 artinya jangan pakai data lama (cache), selalu ambil data terbaru
    df = conn.read(worksheet="Sheet1", ttl=0)
    
    # Bersihkan baris yang benar-benar kosong
    df = df.dropna(how="all")
    if df.empty:
        return []
        
    # Ubah semua isi sel menjadi teks (string) agar aman saat dicari/difilter
    df = df.fillna("").astype(str)
    return df.to_dict(orient="records")

def simpan_laporan(data_baru):
    """Menambahkan 1 laporan baru ke baris paling bawah di Google Sheets."""
    conn = _koneksi()
    daftar_lama = muat_laporan()
    
    # Tambahkan data baru ke daftar yang sudah ada
    daftar_lama.append(data_baru)
    df_baru = pd.DataFrame(daftar_lama, columns=KOLOM)
    
    # Kirim ulang seluruh tabel terbaru ke Google Sheets
    conn.update(worksheet="Sheet1", data=df_baru)

def ubah_status_laporan(id_laporan, status_baru):
    """Mengubah kolom status laporan tertentu berdasarkan ID-nya."""
    conn = _koneksi()
    daftar_data = muat_laporan()
    
    for data in daftar_data:
        if str(data["id"]) == str(id_laporan):
            data["status"] = status_baru
            
    df_baru = pd.DataFrame(daftar_data, columns=KOLOM)
    conn.update(worksheet="Sheet1", data=df_baru)