import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="Visualisasi Data Magnetik",
    layout="wide"
)

st.title("🧲 Visualisasi Data Magnetik")
st.markdown("Aplikasi visualisasi anomali magnetik (observasi, regional, residual)")

# =========================
# SIDEBAR - PENGATURAN
# =========================
st.sidebar.header("⚙ Pengaturan Visualisasi")

# 1️⃣ Pilihan colormap
cmap = st.sidebar.selectbox(
    "Pilih Colormap",
    ["viridis", "plasma", "seismic", "inferno", "gray"]
)

# 2️⃣ Mode skala
scale_mode = st.sidebar.radio(
    "Mode Skala",
    ["Auto", "Manual"]
)

# 3️⃣ Slider vmin & vmax (manual)
vmin = st.sidebar.slider("vmin", -5000, 5000, -1000)
vmax = st.sidebar.slider("vmax", -5000, 5000, 1000)

# 4️⃣ Opsi tambahan: simpan gambar
save_plot = st.sidebar.button("💾 Simpan Plot sebagai Gambar")

# =========================
# LOAD DATA
# =========================
file_data = "test_magnetic.xlsx"  # pastikan file ada

data = pd.read_excel(file_data)

x = data["x"]
y = data["y"]
t_obs = data["t_obs"]

# =========================
# HITUNG REGIONAL & RESIDUAL
# =========================
# Regresi polinomial orde 1 (trend regional)
coef = np.polyfit(x, t_obs, 1)
t_regional = np.polyval(coef, x)

# Residual
t_residual = t_obs - t_regional

# =========================
# PLOT
# =========================
fig, axs = plt.subplots(1, 3, figsize=(18, 5))

# Fungsi contour
def plot_contour(ax, z, title):
    if scale_mode == "Manual":
        c = ax.tricontourf(x, y, z, levels=20, cmap=cmap, vmin=vmin, vmax=vmax)
    else:
        c = ax.tricontourf(x, y, z, levels=20, cmap=cmap)

    ax.set_title(title)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    fig.colorbar(c, ax=ax)

# Observasi
plot_contour(axs[0], t_obs, "Anomali Magnetik Observasi")

# Regional
plot_contour(axs[1], t_regional, "Anomali Magnetik Regional")

# Residual
plot_contour(axs[2], t_residual, "Anomali Magnetik Residual")

st.pyplot(fig)

# =========================
# SIMPAN GAMBAR
# =========================
if save_plot:
    if not os.path.exists("output"):
        os.makedirs("output")

    fig.savefig("output/anomali_magnetik.png", dpi=300)
    st.success("Plot berhasil disimpan di folder output/")