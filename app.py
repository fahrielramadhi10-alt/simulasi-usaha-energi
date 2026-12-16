import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

st.set_page_config(
    page_title="Simulasi Usaha & Energi - Kelompok 8", layout="wide"
)

st.title("Pemodelan Persamaan Usaha dan Energi (Pengangkatan Beban)")
st.caption("Kelompok 8 — Jehan Rohadiansyah, Achmad Wafa Nurur Azmi, Fahriel Ramadhi")

col1, col2 = st.columns([1, 1.4])

with col1:
    st.subheader("Parameter Input")
    m = st.number_input("Massa beban m (kg)", min_value=0.1, value=10.0, step=0.5)
    g = st.number_input("Percepatan gravitasi g (m/s²)", min_value=0.1, value=9.8, step=0.1)
    h = st.number_input("Ketinggian angkat h (m)", min_value=0.1, value=5.0, step=0.5)
    t = st.number_input("Waktu tempuh t (s)", min_value=0.1, value=4.0, step=0.5)
    eta = st.slider("Efisiensi sistem η (%)", min_value=10, max_value=100, value=80) / 100.0

# Perhitungan fisika
W = m * g * h               # Usaha angkat (J)
Em = m * g * h              # Energi potensial / energi mekanik angkat (J)
Pk = W / t                  # Daya keluaran / daya berguna (W)
Pm = Pk / eta if eta > 0 else 0.0   # Daya masukan (W)
E_input = Pm * t            # Energi masukan total (J)
E_loss = E_input - Em       # Energi hilang / rugi energi (J)

with col2:
    st.subheader("Hasil Perhitungan")
    r1, r2, r3 = st.columns(3)
    r1.metric("Usaha (W)", f"{W:.2f} J")
    r2.metric("Energi Mekanik (Em)", f"{Em:.2f} J")
    r3.metric("Rugi Energi (Eloss)", f"{E_loss:.2f} J")

    d1, d2 = st.columns(2)
    d1.metric("Daya Keluaran (Pk)", f"{Pk:.2f} W")
    d2.metric("Daya Masukan (Pm)", f"{Pm:.2f} W")

    # Grafik profil ketinggian & energi terhadap waktu
    waktu = np.linspace(0, t, 100)
    ketinggian = (h / t) * waktu
    energi_angkat = m * g * ketinggian

    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(waktu, energi_angkat, label="Energi Terangkat (J)")
    ax.axhline(E_input, linestyle="--", label="Energi Masukan Total (J)")
    ax.set_xlabel("Waktu t (s)")
    ax.set_ylabel("Energi (J)")
    ax.set_title("Profil Energi Selama Pengangkatan Beban")
    ax.legend()
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)
