import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.set_page_config(page_title="Simulasi Usaha & Energi - Kelompok 8", layout="wide")

st.title("Simulasi Persamaan Usaha & Energi")
st.caption("Kelompok 8 • Pemodelan Fisika Komputasi")

col1, col2 = st.columns([1, 1.5])

with col1:
    st.subheader("Parameter Input")
    m = st.slider("Massa Beban (kg)", 5, 100, 20, step=5)
    h_max = st.slider("Ketinggian Target (m)", 1, 15, 5, step=1)
    t_total = st.slider("Waktu Angkat (s)", 2, 30, 10, step=1)
    eta_persen = st.slider("Efisiensi Motor (%)", 30, 100, 80, step=5)

    g = 10.0
    eta = eta_persen / 100.0

    # Perhitungan Fisika
    W = m * g * h_max
    Em = W / eta
    Pk = W / t_total
    Pm = Em / t_total
    Eloss = Em - W

    st.divider()
    c1, c2 = st.columns(2)
    c1.metric("1. Usaha (W)", f"{W:.1f} J")
    c2.metric("2. Energi Masuk (Em)", f"{Em:.1f} J")
    c1.metric("3. Daya Keluar (Pk)", f"{Pk:.1f} W")
    c2.metric("3. Daya Masuk (Pm)", f"{Pm:.1f} W")
    st.metric("4. Energi Hilang (Eloss)", f"{Eloss:.1f} J")

with col2:
    st.subheader("Visualisasi Simulasi & Grafik")
    t = np.linspace(0, t_total, 60)
    v = h_max / t_total
    W_t = m * g * (v * t)
    Em_t = W_t / eta
    Eloss_t = Em_t - W_t

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4.3), gridspec_kw={'width_ratios': [1, 1.6]})
    fig.patch.set_facecolor('#f8fafc')

    batas_atas = max(6.5, h_max + 1.5)
    ax1.set_xlim(0, 4)
    ax1.set_ylim(-0.5, batas_atas)
    ax1.set_title(f'Simulasi Beban\n(h = {h_max} m, t = {t_total} s)', fontweight='bold', fontsize=10)
    ax1.set_ylabel('Ketinggian (m)')
    ax1.set_xticks([])
    ax1.grid(axis='y', linestyle='--', alpha=0.5)

    ax1.plot([2, 2], [0, batas_atas - 0.5], color='#64748b', linewidth=3)
    ax1.add_patch(patches.Rectangle((1.2, batas_atas - 0.7), 1.6, 0.5, color='#1e293b'))
    ax1.text(2, batas_atas - 0.45, f'MOTOR ({eta_persen}%)', color='white', ha='center', va='center', fontsize=7.5, fontweight='bold')
    ax1.axhline(0, color='#334155', linewidth=3)

    tinggi_box = min(0.7, h_max * 0.4)
    ax1.add_patch(patches.Rectangle((1.5, 0), 1.0, tinggi_box, facecolor='#cbd5e1', edgecolor='#64748b', linestyle='--'))
    ax1.text(2, tinggi_box / 2, 'Awal', ha='center', va='center', fontsize=7, color='#334155')

    ax1.add_patch(patches.Rectangle((1.5, h_max - tinggi_box), 1.0, tinggi_box, facecolor='#0284c7', edgecolor='#0f172a'))
    ax1.text(2, h_max - tinggi_box / 2, f'{m} kg', ha='center', va='center', fontsize=8, color='white', fontweight='bold')
    ax1.annotate('', xy=(3.1, h_max), xytext=(3.1, 0), arrowprops=dict(arrowstyle='->', color='#0284c7', lw=2))
    ax1.text(3.25, h_max / 2, f'v={v:.2f}m/s', color='#0284c7', fontsize=8, fontweight='bold', va='center')

    ax2.plot(t, Em_t, label=f'Em ({Em:.0f} J)', color='#f59e0b', linewidth=2.2)
    ax2.plot(t, W_t, label=f'W ({W:.0f} J)', color='#0284c7', linewidth=2.2)
    ax2.plot(t, Eloss_t, label=f'Eloss ({Eloss:.0f} J)', color='#ef4444', linestyle='--', linewidth=1.8)
    ax2.fill_between(t, W_t, Em_t, color='#fef3c7', alpha=0.5)
    ax2.set_title('Dinamika Energi vs Waktu', fontweight='bold', fontsize=10)
    ax2.set_xlabel('Waktu (s)')
    ax2.set_ylabel('Energi (J)')
    ax2.set_xlim(0, t_total)
    ax2.set_ylim(0, max(1400, Em * 1.15))
    ax2.grid(True, linestyle='--', alpha=0.5)
    ax2.legend(loc='upper left', fontsize=8)

    plt.tight_layout()
    st.pyplot(fig)
