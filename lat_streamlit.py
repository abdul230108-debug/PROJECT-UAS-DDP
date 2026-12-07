import streamlit as st

st.title("Kalkulator BMI")

# buat nyimpen data riwayat BMI pasien
if "data_bmi" not in st.session_state:
    st.session_state.data_bmi = {}

nama = st.text_input("Nama pasien")
berat = st.number_input("Berat (kg)", 0, 200, 70)
tinggi = st.number_input("Tinggi (cm)", 0, 250, 170)

if st.button("Hitung"):
    if nama == "":
        st.warning("Nama pasien harus diisi dulu.")
    elif tinggi <= 0:
        st.warning("Tinggi badan harus lebih dari 0 cm.")
    else:
        bmi = berat / ((tinggi / 100) ** 2)
        hasil_bmi = round(bmi, 2)

        st.metric("BMI", hasil_bmi)
        st.write("Nama Pasien:", nama)

        # tampilan kotak warna berdasarkan kategori BMI
        if hasil_bmi < 18.5:
            st.warning("Kategori: Kurus (Berat badan kurang, perbanyak asupan nutrisi)")
        elif hasil_bmi < 25:
            st.success("Kategori: Normal (Berat badan ideal, pertahankan pola hidup sehat)")
        elif hasil_bmi < 30:
            st.warning("Kategori: Gemuk (Berat badan berlebih, mulai atur pola makan dan olahraga)")
        else:
            st.error("Kategori: Obesitas (Risiko kesehatan tinggi, disarankan konsultasi ke dokter)")

        # simpan nama dan nilai BMI ke session_state
        st.session_state.data_bmi[nama] = hasil_bmi

# tampilkan grafik full lebar tapi tingginya pas
if len(st.session_state.data_bmi) > 0:
    st.divider()
    st.subheader("Grafik Perbandingan BMI Pasien")
    st.bar_chart(st.session_state.data_bmi, height=250, use_container_width=True)