from __future__ import annotations

import io
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =========================
# Page config (HARUS DI ATAS)
# =========================
st.set_page_config(page_title="People Analytics Dashboard", layout="wide")

# =========================
# Sidebar CSS (menu seperti contoh)
# =========================
SIDEBAR_CSS = """
<style>
section[data-testid="stSidebar"]{
  background: #d9d9d9;
  border-right: 1px solid #eef2f7;
  width: 290px !important;
}
section[data-testid="stSidebar"] > div{
  padding: 22px 18px 18px 18px;
}

/* Section titles */
.sb-section{
  font-size: 11px;
  font-weight: 800;
  color: #153E62;
  letter-spacing: .06em;
  text-transform: uppercase;
  margin: 12px 0 6px 2px;
}

/* Divider line */
.sb-divider{
  height:1px;
  background:#eef2f7;
  margin: 14px 0;
}

/* Menu radio styling */
div[role="radiogroup"] > label{
  border: 1px solid transparent;
  border-radius: 14px;
  padding: 10px 12px;
  margin: 4px 0;
}
div[role="radiogroup"] > label:hover{
  background:#FFff;
  border-color:#e5e7eb;
}
div[role="radiogroup"] > label span{
  font-size: 14px;
  font-weight: 600;
  color:#Ffff;
}
div[role="radiogroup"] > label:has(input:checked){
  background:#eef4ff;
  border-color:#dbe7ff;
}

/* Help card */
.sb-help{
  margin-top: 18px;
  border-radius: 18px;
  background:#eef4ff;
  border: 1px solid #dbe7ff;
  padding: 14px;
  display:flex;
  gap:12px;
  align-items:flex-end;
}
.sb-help-figure{
  width: 74px;
  height: 110px;
  border-radius: 16px;
  background: linear-gradient(180deg, #f3f4f6, #e5e7eb);
  display:flex;
  align-items:center;
  justify-content:center;
  font-size: 11px;
  color:#FF9100;
}
.sb-help-text h4{
  margin:0;
  font-size:12px;
  font-weight:900;
  color:#FF9100;
}
.sb-help-text p{
  margin:4px 0 10px 0;
  font-size:11px;
  color:#FF9100;
  line-height:1.2;
}
.sb-help-btn{
  display:inline-block;
  padding: 9px 12px;
  border-radius: 12px;
  background:#3b82f6;
  color:#FF9100 !important;
  font-weight:900;
  font-size:12px;
  text-decoration:none;
}
.sb-help-btn:hover{ background:#2563eb; }
</style>
"""
st.markdown(SIDEBAR_CSS, unsafe_allow_html=True)

# =========================
# Logo path (tidak mengubah value file kamu)
# =========================
LOGO_PATH = Path("assets/GKL38_logo_kota_surabaya - Koleksilogo.com.png")

# =========================
# Data utilities
# =========================
DEFAULT_EXCEL_PATH = r"C:\Myyyyy\COLLAGE\MAGANG\Project Magang\Data People Analytics.xlsx"


@st.cache_data(show_spinner=False)
def load_excel_from_bytes(file_bytes: bytes) -> pd.DataFrame:
    df = pd.read_excel(io.BytesIO(file_bytes))  # engine auto
    df.columns = df.columns.astype(str).str.strip().str.lower()
    return df


@st.cache_data(show_spinner=False)
def load_excel_from_path(path_str: str) -> pd.DataFrame:
    p = Path(path_str)
    if not p.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {p}")
    df = pd.read_excel(p)  # engine auto
    df.columns = df.columns.astype(str).str.strip().str.lower()
    return df


def safe_int(x) -> int:
    try:
        if pd.isna(x):
            return 0
        return int(x)
    except Exception:
        return 0


def ensure_required_columns(df: pd.DataFrame, required: list[str]) -> None:
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Kolom wajib tidak ditemukan: {missing}. Kolom yang ada: {list(df.columns)}")


# =========================
# Sidebar: Brand + menu + profile + account + help
# =========================
with st.sidebar:
    # BRAND (logo + title)
    c1, c2 = st.columns([0.22, 0.78], gap="small")
    with c1:
        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=44)
        else:
            st.warning("Logo tidak ditemukan di assets/")

    with c2:
        st.markdown(
            """
            <div style="padding-top:2px;">
              <div style="font-size:16px; font-weight:800; color:#111827;">Pemerintah Kota Surabaya</div>
              <div style="font-size:12px; font-weight:600; color:#6b7280;">People Analytics</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sb-section">Menu</div>', unsafe_allow_html=True)
    menu = st.radio(
        label="",
        options=["Analytics", "Products", "Messages", "Customers"],
        index=0,
        format_func=lambda x: {
            "Analytics": "▦  Analytics",
            "Products": "▢  Products",
            "Messages": "✉  Messages",
            "Customers": "👤  Customers",
        }[x],
    )

    st.markdown('<div class="sb-divider"></div>', unsafe_allow_html=True)

    st.markdown('<div class="sb-section">User Profile</div>', unsafe_allow_html=True)
    nama = st.text_input("Nama", "Pengguna")
    usia = st.slider("Usia", 0, 100, 25)
    tampil_grafik_acak = st.checkbox("Tampilkan grafik demo", value=False)

    st.markdown('<div class="sb-divider"></div>', unsafe_allow_html=True)

    st.markdown('<div class="sb-section">Account</div>', unsafe_allow_html=True)
    account = st.radio(
        label="",
        options=["Settings", "Sign Out"],
        index=0,
        format_func=lambda x: {"Settings": "⚙  Settings", "Sign Out": "↩  Sign Out"}[x],
    )

    st.markdown(
        """
        <div class="sb-help">
          <div class="sb-help-figure">figure</div>
          <div class="sb-help-text">
            <h4>Need help</h4>
            <p>feel free to contact</p>
            <a class="sb-help-btn" href="#" onclick="return false;">Get support</a>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# =========================
# Header area (main)
# =========================
st.write(f"Hello, **{nama}**. Usia Anda: **{usia}**")

# Optional demo chart (dari kode awalmu)
if tampil_grafik_acak:
    st.subheader("Grafik Demo (Acak)")
    data = pd.DataFrame({"x": np.arange(10), "y": np.random.randn(10)})
    fig, ax = plt.subplots()
    ax.plot(data["x"], data["y"])
    ax.set_title("Grafik Acak")
    st.pyplot(fig)

# =========================
# Pages
# =========================
def page_analytics():
    st.title("Dashboard People Analytics")

    # --- Data source controls ---
    with st.expander("Data Source", expanded=True):
        c1, c2 = st.columns([1, 1], gap="large")

        with c1:
            st.write("**Opsi A — Upload Excel**")
            uploaded = st.file_uploader("Upload file .xlsx", type=["xlsx", "xls"])

        with c2:
            st.write("**Opsi B — Path lokal**")
            excel_path = st.text_input("Excel path", value=DEFAULT_EXCEL_PATH)

    # Load data: prefer uploader
    try:
        if uploaded is not None:
            df = load_excel_from_bytes(uploaded.getvalue())
            source_label = f"Upload: {uploaded.name}"
        else:
            df = load_excel_from_path(excel_path)
            source_label = f"Path: {excel_path}"

        st.success(f"Data berhasil dimuat. ({source_label})")
    except Exception as e:
        st.error("Gagal membaca file Excel.")
        st.code(str(e))
        st.stop()

    # Required column checks (sesuaikan kalau kolommu beda)
    try:
        ensure_required_columns(df, required=["kecamatan"])
    except Exception as e:
        st.error("Struktur kolom tidak sesuai.")
        st.code(str(e))
        st.stop()

    # Normalize kecamatan
    df["kecamatan"] = df["kecamatan"].astype(str).str.strip()

    # Sidebar filter khusus analytics (pakai sidebar yang sama)
    st.sidebar.markdown('<div class="sb-divider"></div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sb-section">Filter Data</div>', unsafe_allow_html=True)

    kec_list = sorted(df["kecamatan"].dropna().unique().tolist())
    selected_kec = st.sidebar.multiselect("Kecamatan", options=kec_list, default=kec_list)

    filtered = df[df["kecamatan"].isin(selected_kec)].copy()

    # KPI area
    st.subheader("Ringkasan")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Jumlah Kecamatan (terfilter)", len(filtered))

    # KPI opsional kalau kolom tersedia
    total_warga = filtered["jumlah_warga"].sum() if "jumlah_warga" in filtered.columns else None
    total_miskin = filtered["warga_miskin"].sum() if "warga_miskin" in filtered.columns else None

    with col2:
        st.metric("Total Warga", f"{safe_int(total_warga):,}" if total_warga is not None else "—")

    with col3:
        st.metric("Total Warga Miskin", f"{safe_int(total_miskin):,}" if total_miskin is not None else "—")

    with col4:
        if total_warga is not None and total_miskin is not None and safe_int(total_warga) > 0:
            pct = (float(total_miskin) / float(total_warga)) * 100
            st.metric("Persentase Miskin", f"{pct:.2f}%")
        else:
            st.metric("Persentase Miskin", "—")

    st.divider()

    # Chart area
    st.subheader("Visualisasi")

    numeric_cols = [c for c in filtered.columns if c != "kecamatan" and pd.api.types.is_numeric_dtype(filtered[c])]
    if "jumlah_warga" in filtered.columns:
        default_metric = "jumlah_warga"
    elif numeric_cols:
        default_metric = numeric_cols[0]
    else:
        default_metric = None

    cA, cB = st.columns([1, 1], gap="large")

    with cA:
        if default_metric is None:
            st.warning("Tidak ada kolom numerik untuk dibuat grafik.")
        else:
            metric = st.selectbox(
                "Pilih metrik",
                options=numeric_cols,
                index=(numeric_cols.index(default_metric) if default_metric in numeric_cols else 0),
            )
            chart_df = (
                filtered[["kecamatan", metric]]
                .dropna()
                .sort_values(metric, ascending=False)
                .set_index("kecamatan")
            )
            st.bar_chart(chart_df[[metric]])

    with cB:
        st.write("**Data Quality (ringkas)**")
        dq = filtered.isna().sum().rename("missing").to_frame()
        st.dataframe(dq, use_container_width=True)

    st.divider()

    # Table + download
    st.subheader("Data")
    st.dataframe(filtered, use_container_width=True)

    st.download_button(
        "Download CSV (terfilter)",
        filtered.to_csv(index=False).encode("utf-8"),
        file_name="people_analytics_filtered.csv",
        mime="text/csv",
    )


def page_products():
    st.title("Products")
    product_data = {
        "Product": [
            ":material/devices: Widget Pro",
            ":material/smart_toy: Smart Device",
            ":material/inventory: Premium Kit",
        ],
        "Category": [":blue[Electronics]", ":green[IoT]", ":violet[Bundle]"],
        "Stock": ["🟢 Full", "🟡 Low", "🔴 Empty"],
        "Units sold": [1247, 892, 654],
        "Revenue": [125000, 89000, 98000],
    }
    st.table(product_data)


def page_messages():
    st.title("Messages")
    st.info("Halaman ini placeholder. Kalau kamu punya analisis/messages, kita bisa isi.")


def page_customers():
    st.title("Customers")
    st.info("Halaman ini placeholder. Kalau kamu punya analisis/customers, kita bisa isi.")


# Simple router
if menu == "Analytics":
    page_analytics()
elif menu == "Products":
    page_products()
elif menu == "Messages":
    page_messages()
elif menu == "Customers":
    page_customers()

# Account actions (placeholder behavior)
if account == "Sign Out":
    st.sidebar.warning("Sign Out dipilih. (Di Streamlit biasanya ini hanya UI, bukan auth real.)")
