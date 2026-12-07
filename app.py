import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Bank Sampah",
    page_icon="♻️"
)

# Judul aplikasi
st.title("Aplikasi Pencatatan Bank Sampah")
st.markdown("---")

# Menu pilihan
st.sidebar.title("Pilihan Menu")

menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Beranda", "Input Sampah", "Data Sampah", "Riwayat"]
)

# Menyimpan data
if "data_sampah" not in st.session_state:
    st.session_state.data_sampah = []

# Fungsi menghitung harga
def hitung_total(berat, harga):
    total = berat * harga
    return total


# HALAMAN BERANDA
if menu == "Beranda":

    st.title("Selamat Datang di Bank Sampah")
    st.write(
    "Bank Sampah merupakan aplikasi untuk mencatat "
    "sampah yang dapat didaur ulang. "
    "Melalui aplikasi ini, data sampah dapat dikelola "
    "dengan lebih mudah, teratur dan memiliki nilai ekonomi."
)

    st.subheader("Jenis Sampah Yang Dapat Disetorkan")

    st.write("♻️ Plastik")
    st.write("📄 Kertas")
    st.write("📦 Kardus")
    st.write("🥫 Kaleng")
    st.write("🍾 Botol Kaca")


# HALAMAN INPUT SAMPAH
elif menu == "Input Sampah":

    st.header("Input Data Sampah")

    st.write("Masukkan data sampah yang ingin disetorkan.")

    nama = st.text_input("Masukkan Nama Penyetor")

    jenis = st.selectbox(
        "Pilih Jenis Sampah",
        ["Plastik", "Kertas", "Kardus", "Kaleng", "Botol Kaca"]
    )

    berat = st.number_input(
        "Masukkan Berat Sampah (Kg)",
        min_value=0.0,
        step=0.5
    )

    harga = st.number_input(
        "Masukkan Harga per Kg (Rp)",
        min_value=0,
        value=2000
    )

    total = hitung_total(berat, harga)

    st.write("Total Harga = Berat × Harga per Kg")

    st.write(f"Total Harga Sampah: Rp{total:,.0f}")

    if st.button("Simpan Data"):

        if nama != "" and berat > 0:

            data_baru = {
                "Nama": nama,
                "Jenis Sampah": jenis,
                "Berat (Kg)": berat,
                "Harga per Kg": harga,
                "Total Harga": total
            }

            st.session_state.data_sampah.append(data_baru)

            st.success("Data berhasil disimpan!")

        else:
            st.warning("Nama dan berat sampah harus diisi.")


# HALAMAN DATA SAMPAH
elif menu == "Data Sampah":

    st.title("Data Sampah")
    st.write("Berikut daftar sampah yang sudah disetorkan.")

    if len(st.session_state.data_sampah) > 0:

        tabel = pd.DataFrame(st.session_state.data_sampah)

        tabel.index = range(1, len(tabel) + 1)
        tabel.index.name = "No"
    
        st.dataframe(tabel, use_container_width=True)

    else:
        st.info("Belum ada data sampah.")


# HALAMAN RIWAYAT
elif menu == "Riwayat":

    st.header("Riwayat Penyetoran")

    if len(st.session_state.data_sampah) > 0:

        tabel = pd.DataFrame(st.session_state.data_sampah)

        tabel.insert(0, "No", range(1, len(tabel) + 1))

        st.dataframe(tabel, use_container_width=True, hide_index=True)

        total_berat = sum(
            item["Berat (Kg)"]
            for item in st.session_state.data_sampah
        )

        total_harga = sum(
            item["Total Harga"]
            for item in st.session_state.data_sampah
        )

        st.divider()

        st.subheader("Ringkasan Penyetoran")

        st.write("Jumlah transaksi:", len(tabel))
        st.write("Total berat sampah:", total_berat, "Kg")
        st.write(f"Total nilai sampah: Rp{total_harga:,.0f}")

    else:
        st.info("Belum ada riwayat penyetoran.")