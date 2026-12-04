import streamlit as st
import calendar
from datetime import datetime

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalender dan Tahun Kabisat",
    page_icon="📅",
    layout="wide"
)

# CSS tampilan
st.markdown("""
<style>
    .main {
        background-color: #f4f7fb;
    }
    .judul {
        text-align: center;
        color: #2563eb;
        font-size: 32px;
        font-weight: bold;
    }
    .deskripsi {
        text-align: center;
        color: #64748b;
        font-size: 16px;
    }
    .hasil {
        background-color: #e0f2fe;
        padding: 18px;
        border-radius: 12px;
        text-align: center;
        color: #075985;
        font-size: 20px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Judul aplikasi
st.markdown(
    '<div class="judul">📅 Pengecek Tahun Kabisat dan Kalender Bulanan</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="deskripsi">Aplikasi sederhana untuk memeriksa tahun kabisat dan melihat kalender bulanan.</div>',
    unsafe_allow_html=True
)

st.divider()

# Fungsi pengecek tahun kabisat
def cek_kabisat(tahun):
    return (tahun % 400 == 0) or (
        tahun % 4 == 0 and tahun % 100 != 0
    )

# Pilihan menu
tab1, tab2 = st.tabs([
    "🔍 Pengecek Tahun Kabisat",
    "📆 Kalender Bulanan"
])

# TAB 1: Pengecek tahun kabisat
with tab1:
    st.subheader("Pengecek Tahun Kabisat")

    tahun = st.number_input(
        "Masukkan tahun yang ingin diperiksa:",
        min_value=1,
        max_value=9999,
        value=datetime.now().year,
        step=1
    )

    if st.button("Periksa Tahun", type="primary"):
        if cek_kabisat(int(tahun)):
            st.success(
                f"Tahun {int(tahun)} merupakan TAHUN KABISAT."
            )
            st.info("Jumlah hari pada tahun ini adalah 366 hari.")
        else:
            st.warning(
                f"Tahun {int(tahun)} BUKAN tahun kabisat."
            )
            st.info("Jumlah hari pada tahun ini adalah 365 hari.")

    with st.expander("Bagaimana cara menentukan tahun kabisat?"):
        st.write("""
        Tahun termasuk tahun kabisat apabila:
        - Habis dibagi 400, atau
        - Habis dibagi 4 tetapi tidak habis dibagi 100.

        Contoh:
        - 2024 adalah tahun kabisat.
        - 2025 bukan tahun kabisat.
        - 2000 adalah tahun kabisat.
        - 1900 bukan tahun kabisat.
        """)

# TAB 2: Kalender bulanan
with tab2:
    st.subheader("Kalender Bulanan")

    kolom1, kolom2 = st.columns(2)

    with kolom1:
        bulan = st.selectbox(
            "Pilih Bulan:",
            options=list(range(1, 13)),
            format_func=lambda x: calendar.month_name[x]
        )

    with kolom2:
        tahun_kalender = st.number_input(
            "Pilih Tahun:",
            min_value=1,
            max_value=9999,
            value=datetime.now().year,
            step=1,
            key="tahun_kalender"
        )

    st.divider()

    # Membuat kalender
    nama_bulan = calendar.month_name[bulan]

    st.markdown(
        f"<h2 style='text-align:center;color:#2563eb;'>"
        f"{nama_bulan} {int(tahun_kalender)}</h2>",
        unsafe_allow_html=True
    )

    # Mengatur kalender dimulai dari hari Senin
    kalender = calendar.Calendar(firstweekday=0)
    daftar_minggu = kalender.monthdayscalendar(
        int(tahun_kalender), bulan
    )

    # Nama hari
    hari = ["Senin", "Selasa", "Rabu", "Kamis",
            "Jumat", "Sabtu", "Minggu"]

    kolom_hari = st.columns(7)

    for i, nama_hari in enumerate(hari):
        kolom_hari[i].markdown(
            f"**{nama_hari}**"
        )

    # Menampilkan tanggal
    for minggu in daftar_minggu:
        kolom_tanggal = st.columns(7)

        for i, tanggal in enumerate(minggu):
            if tanggal == 0:
                kolom_tanggal[i].write(" ")
            elif i == 6:
                kolom_tanggal[i].markdown(
                    f"<div style='background:#fee2e2;"
                    f"padding:12px;text-align:center;"
                    f"border-radius:8px;color:#b91c1c;'>"
                    f"<b>{tanggal}</b></div>",
                    unsafe_allow_html=True
                )
            else:
                kolom_tanggal[i].markdown(
                    f"<div style='background:#dbeafe;"
                    f"padding:12px;text-align:center;"
                    f"border-radius:8px;color:#1e40af;'>"
                    f"<b>{tanggal}</b></div>",
                    unsafe_allow_html=True
                )

    # Informasi bulan dan tahun
    jumlah_hari = calendar.monthrange(
        int(tahun_kalender), bulan
    )[1]

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Nama Bulan", nama_bulan)
    col2.metric("Jumlah Hari", f"{jumlah_hari} hari")
    col3.metric(
        "Jenis Tahun",
        "Kabisat" if cek_kabisat(int(tahun_kalender))
        else "Bukan Kabisat"
    )

# Footer
st.divider()
st.markdown(
    "<center>© 2026 | Aplikasi Kalender dan Tahun Kabisat"
    "<br>Dibuat menggunakan Python dan Streamlit</center>",
    unsafe_allow_html=True
)
