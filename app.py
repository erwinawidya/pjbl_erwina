import streamlit as st

st.set_page_config(
    page_title = "perhitungan matematika",
    page_icon = ":fire:"
)

with st.sidebar:
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.image("logo2")
    st.title("bangun datar")
    pilihan = st.selectbox("pilihan bangun datar",["persegi","persegi panjang","lingkaran","segitiga","jajar genjang"])
    st.caption("Dibuat Dengan :fire: oleh **Erwina Widya**")

match pilihan:
    case "persegi":
        st.title("persegi")
        st.markdown("menghitung `luas` dan `keliling` persegi")
        sisi = st.number_input("Masukkan sisi")
        if st.button("Hitung", type="primary"):
            luas = sisi * sisi
            keliling = 4 * sisi
            st.success(f"Luas persegi adalah {luas} dan kelilingnya adalah {keliling}")
            st.balloons()

    case "persegi panjang":
        st.title("persegi panjang")
        st.markdown("Menghitung `luas` dan `keliling` persegi panjang")
        panjang = st.number_input("masukkan panjang")
        lebar = st.number_input("masukkan lebar")
        if st.button("Hitung", type="primary"):
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)
            st.success(f"Luas persegi panjang adalah {luas} dan kelilingnya adalah {keliling}")
            st.balloons()

    case "lingkaran":
        st.title("Lingkaran")
        st.markdown("Menghitung `luas` dan `keliling` lingkaran")
        jarijari = st.number_input("masukan jari-jari")
        if st.button("Hitung", type="primary"):
            luas = 3,14 * jarijari * jarijari
            keliling = 2 * 3,14 *jarijari
            st.success(f"Luas lingkaran adalah {luas} keliling adalah {keliling}")
            st.balloons()

    case "segitiga":
        st.title("Segitiga")
        st.markdown("Menghitung `luas` dan `keliling` segitiga")
        alas = st.number_input("Masukkan alas")
        tinggi = st.number_input("Masukkan tinggi")
        if st.button("Hitung", type="primary"):
            luas = 0.5 * alas * tinggi
            keliling = 3 * alas
            st.success(f"Luas segitiga adalah {luas} keliling adalah {keliling}")
            st.balloons()

    case "jajar genjang":
        st.title("Jajar Genjang")
        st.markdown("Menghitung `luas` dan `keliling` jajar genjang")
        alas = st.number_input("Masukkan alas")
        tinggi = st.number_input("Masukkan tinggi")
        sisi_miring = st.number_input("Masukkan sisi miring")
        if st.button("Hitung", type="primary"):
            luas = alas * tinggi
            keliling = 2 * (alas + sisi_miring)
            st.success(f"Luas jajar genjang adalah {luas} dan kelilingnya adalah {keliling}")
            st.balloons()
    case _ :
        st.error("terjadi kesalahan")
