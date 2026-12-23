import math
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

st.set_page_config(
    page_title="Analisis Profitabilitas Penjualan Multi-Channel",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Tema Visual: Biru Tua, Biru, Biru Sky, Putih, Slate (Merah hanya untuk Rugi/Bahaya) ---
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFFFFF;
        color: #0F172A;
    }
    section[data-testid="stSidebar"] {
        background-color: #F8FAFC;
        border-right: 1px solid #E2E8F0;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
    }
    h1, h2, h3 {
        color: #0F172A;
    }

    /* Hero Banner Atas */
    .hero-banner {
        background: linear-gradient(135deg, #1E3A8A 0%, #1D4ED8 60%, #0284C7 100%);
        border-radius: 14px;
        padding: 24px 28px;
        color: #FFFFFF;
        margin-bottom: 1rem;
        box-shadow: 0 4px 14px rgba(30, 58, 138, 0.14);
    }
    .hero-title {
        font-size: 1.85rem;
        font-weight: 800;
        color: #FFFFFF;
        margin: 0 0 8px 0;
        letter-spacing: -0.02em;
    }
    .hero-subtitle {
        font-size: 1rem;
        color: #E0F2FE;
        margin: 0;
        line-height: 1.55;
        max-width: 920px;
    }
    .source-note {
        font-size: 0.88rem;
        color: #475569;
        line-height: 1.55;
        margin-bottom: 1.1rem;
    }

    /* Navigasi Tab: Dibuat Jelas & Modern */
    div[data-baseweb="tab-list"] {
        background-color: #EFF6FF;
        padding: 6px;
        border-radius: 12px;
        gap: 8px;
        border: 1px solid #BFDBFE;
        margin-bottom: 1.25rem;
    }
    button[data-baseweb="tab"] {
        background-color: transparent;
        color: #1E3A8A;
        font-size: 0.96rem;
        font-weight: 600;
        padding: 10px 20px;
        border-radius: 8px;
        border: none !important;
        transition: all 0.2s ease;
    }
    button[data-baseweb="tab"]:hover {
        background-color: #DBEAFE;
        color: #1E3A8A;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background-color: #1E3A8A !important;
        color: #FFFFFF !important;
        font-weight: 700;
        box-shadow: 0 2px 6px rgba(30, 58, 138, 0.25);
    }
    div[data-baseweb="tab-highlight"] {
        display: none !important;
    }
    div[data-baseweb="tab-border"] {
        display: none !important;
    }

    /* Kartu KPI (Responsif terhadap lebar kartu & zoom browser) */
    div[data-testid="stMetric"] {
        container-type: inline-size;
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-top: 4px solid #2563EB;
        border-radius: 12px;
        padding: 14px 14px;
        box-shadow: 0 1px 4px rgba(15, 23, 42, 0.04);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 14px rgba(30, 58, 138, 0.08);
    }
    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricLabel"] * {
        color: #475569;
        font-weight: 600;
        font-size: clamp(0.68rem, 5.5cqw, 0.88rem) !important;
        white-space: normal !important;
    }
    div[data-testid="stMetricValue"],
    div[data-testid="stMetricValue"] * {
        color: #0F172A;
        font-weight: 800;
        font-size: clamp(0.8rem, 10cqw, 1.85rem) !important;
        line-height: 1.2 !important;
    }
    div[data-testid="stMetricDelta"],
    div[data-testid="stMetricDelta"] * {
        font-size: clamp(0.66rem, 5cqw, 0.84rem) !important;
        white-space: normal !important;
    }

    /* Chip Multiselect Biru Tua */
    span[data-baseweb="tag"] {
        background-color: #1E3A8A !important;
        color: #FFFFFF !important;
        border-radius: 6px !important;
    }
    span[data-baseweb="tag"] svg {
        fill: #FFFFFF !important;
    }

    /* Tombol Reset Sidebar */
    section[data-testid="stSidebar"] button[kind="primary"] {
        background-color: #1E3A8A;
        border-color: #1E3A8A;
        color: #FFFFFF;
        font-weight: 600;
        border-radius: 8px;
    }
    section[data-testid="stSidebar"] button[kind="primary"]:hover {
        background-color: #1D4ED8;
        border-color: #1D4ED8;
        color: #FFFFFF;
    }

    /* Header Section di dalam Tab */
    .section-intro {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #38BDF8;
        border-radius: 10px;
        padding: 12px 16px;
        margin-bottom: 1.2rem;
        color: #334155;
        font-size: 0.94rem;
        line-height: 1.5;
    }
    .section-intro b {
        color: #0F172A;
    }

    /* Kotak Insight Bisnis */
    .insight-box {
        background-color: #F0F9FF;
        border: 1px solid #BAE6FD;
        border-left: 5px solid #0284C7;
        border-radius: 10px;
        padding: 16px 20px;
        margin-top: 1.25rem;
        margin-bottom: 1rem;
        color: #0F172A;
        line-height: 1.65;
        font-size: 0.94rem;
    }
    .insight-title {
        color: #1E3A8A;
        font-weight: 700;
        font-size: 1.02rem;
        margin-bottom: 8px;
    }
    .insight-box ul {
        margin: 0;
        padding-left: 1.2rem;
    }
    .insight-box li {
        margin-bottom: 6px;
    }

    /* Banner Status Kalkulator */
    .status-profit {
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        border-left: 5px solid #1E3A8A;
        color: #1E3A8A;
        padding: 14px 18px;
        border-radius: 10px;
        font-size: 1.05rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    .status-loss {
        background-color: #FEF2F2;
        border: 1px solid #FECACA;
        border-left: 5px solid #DC2626;
        color: #991B1B;
        padding: 14px 18px;
        border-radius: 10px;
        font-size: 1.05rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    .step-guide-box {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 1.25rem;
        color: #334155;
        font-size: 0.92rem;
        line-height: 1.6;
    }
    .kpi-danger {
        color: #DC2626;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def format_rp_compact(value: float) -> str:
    """Format nominal Rupiah menjadi ringkas (M, jt, rb)."""
    sign = "-" if value < 0 else ""
    abs_val = abs(value)
    if abs_val >= 1_000_000_000:
        return f"{sign}Rp{abs_val / 1_000_000_000:,.2f} M".replace(",", "X").replace(".", ",").replace("X", ".")
    if abs_val >= 1_000_000:
        return f"{sign}Rp{abs_val / 1_000_000:,.2f} jt".replace(",", "X").replace(".", ",").replace("X", ".")
    if abs_val >= 1_000:
        return f"{sign}Rp{abs_val / 1_000:,.1f} rb".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{sign}Rp{abs_val:,.0f}".replace(",", ".")


def format_rp_full(value: float) -> str:
    """Format nominal Rupiah lengkap dengan pemisah ribuan titik."""
    sign = "-" if value < 0 else ""
    return f"{sign}Rp{abs(value):,.0f}".replace(",", ".")


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv("data/retail_indonesia_55k.csv")
    df["is_loss"] = df["profit"] < 0
    return df


@st.cache_data
def build_reference_tables(df: pd.DataFrame):
    """Hitung tabel referensi produk & rata-rata biaya historis per channel untuk kalkulator."""
    temp = df.copy()
    temp["unit_prod_cost"] = temp["biaya_produksi"] / temp["qty"]
    temp["platform_rate"] = temp["biaya_platform"] / temp["total_penjualan"]

    products = (
        temp.groupby(["product_id", "nama_produk", "kategori"], as_index=False)
        .agg(
            harga_list=("harga_list", "first"),
            unit_prod_cost=("unit_prod_cost", "mean"),
        )
        .sort_values("nama_produk")
    )

    channel_costs = (
        temp.groupby("channel_penjualan", as_index=False)
        .agg(
            avg_shipping=("biaya_pengiriman", "mean"),
            avg_packing=("biaya_packing", "mean"),
            avg_platform_rate=("platform_rate", "mean"),
        )
    )
    return products, channel_costs


df = load_data()
products_ref, channel_costs_ref = build_reference_tables(df)

all_channels = ["Toko", "Shopee", "Tokopedia", "Website"]
all_categories = sorted(df["kategori"].unique().tolist())
month_order = (
    df[["bulan_num", "bulan"]]
    .drop_duplicates()
    .sort_values("bulan_num")["bulan"]
    .tolist()
)

# --- Session State Filter (Default Kosong = Semua Data) ---
if "filter_channels" not in st.session_state:
    st.session_state.filter_channels = []
if "filter_categories" not in st.session_state:
    st.session_state.filter_categories = []
if "filter_months" not in st.session_state:
    st.session_state.filter_months = []


def reset_all_filters():
    st.session_state.filter_channels = []
    st.session_state.filter_categories = []
    st.session_state.filter_months = []


# --- Hero Banner & Catatan Sumber Data ---
st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-title">📊 Analisis Profitabilitas Penjualan Multi-Channel</div>
        <p class="hero-subtitle">
            Omzet besar belum tentu bikin dompet toko tebal. Dashboard ini membantu tim bisnis membandingkan
            <b>untung bersih sebenarnya</b> di Toko fisik, Shopee, Tokopedia, dan Website, sekaligus melacak order yang diam-diam rugi,
            hingga mengecek batas aman diskon sebelum promo dijalankan.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="source-note">
        <b>Catatan & Sumber Dataset:</b> Data ini bersumber dari <i>Indonesian Retail Sales & Cost Dataset</i> (retail_indonesia_55k.csv) di <a href="https://www.kaggle.com/datasets/lycusbendln/indonesian-retail-sales-and-cost-dataset" target="_blank" style="color:#1D4ED8; text-decoration:none; font-weight:600;">Kaggle</a>, mencakup 55.000 transaksi dengan 37 kolom selama periode Januari–Desember 2024 tanpa data kosong maupun duplikat.
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Sidebar Filter ---
with st.sidebar:
    st.header("🎛️ Filter Data")
    st.caption(
        "Kosong = **semua data** ditampilkan. Pilih opsi tertentu jika ingin memfokuskan analisis di **Tab 1 & Tab 2**."
    )

    st.button(
        "🔄 Reset ke Semua Data",
        on_click=reset_all_filters,
        use_container_width=True,
        type="primary",
    )

    selected_channels = st.multiselect(
        "Channel Penjualan",
        options=all_channels,
        placeholder="Semua channel (default)",
        key="filter_channels",
    )

    selected_categories = st.multiselect(
        "Kategori Produk",
        options=all_categories,
        placeholder="Semua kategori (default)",
        key="filter_categories",
    )

    selected_months = st.multiselect(
        "Bulan (2024)",
        options=month_order,
        placeholder="Semua bulan (default)",
        key="filter_months",
    )

    ch_status = "Semua" if not selected_channels else f"{len(selected_channels)}/{len(all_channels)}"
    cat_status = "Semua" if not selected_categories else f"{len(selected_categories)}/{len(all_categories)}"
    mo_status = "Semua" if not selected_months else f"{len(selected_months)}/{len(month_order)}"

    st.divider()
    st.caption(
        f"Filter aktif: **{ch_status}** channel • "
        f"**{cat_status}** kategori • "
        f"**{mo_status}** bulan"
    )

filtered_df = df.copy()
if selected_channels:
    filtered_df = filtered_df[filtered_df["channel_penjualan"].isin(selected_channels)]
if selected_categories:
    filtered_df = filtered_df[filtered_df["kategori"].isin(selected_categories)]
if selected_months:
    filtered_df = filtered_df[filtered_df["bulan"].isin(selected_months)]

# --- Navigasi 3 Tab ---
tab1, tab2, tab3 = st.tabs(
    [
        "📊 1. Ringkasan Channel",
        "🔍 2. Order Rugi & Efek Diskon",
        "🧮 3. Kalkulator Untung/Rugi",
    ]
)

# ==============================================================================
# TAB 1: RINGKASAN & PERBANDINGAN CHANNEL
# ==============================================================================
with tab1:
    st.markdown(
        """
        <div class="section-intro">
            <b>Tujuan tab ini:</b> Melihat performa penjualan dan menjawab pertanyaan simpel:
            <i>"Dari mana uang masuk paling banyak, dan jalur mana yang paling banyak menyisakan untung bersih?"</i>
        </div>
        """,
        unsafe_allow_html=True,
    )

    total_sales = filtered_df["total_penjualan"].sum()
    total_cost = filtered_df["total_biaya"].sum()
    total_profit = filtered_df["profit"].sum()
    margin_pct = (total_profit / total_sales * 100) if total_sales > 0 else 0.0
    total_orders = len(filtered_df)
    loss_orders_count = int(filtered_df["is_loss"].sum())

    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
        "Total Penjualan (Omzet)",
        format_rp_compact(total_sales),
        f"{total_orders:,} transaksi".replace(",", "."),
        delta_color="off",
    )
    c2.metric(
        "Total Biaya Keluar",
        format_rp_compact(total_cost),
        f"{(total_cost / total_sales * 100):.1f}% dari omzet" if total_sales > 0 else "0%",
        delta_color="off",
    )
    c3.metric(
        "Profit Bersih (Untung Asli)",
        format_rp_compact(total_profit),
        f"{loss_orders_count:,} order rugi".replace(",", ".") if loss_orders_count > 0 else "0 order rugi",
        delta_color="inverse" if loss_orders_count > 0 else "off",
    )
    c4.metric(
        "Margin Bersih",
        f"{margin_pct:.2f}%",
        "Untung dari tiap Rp100 omzet",
        delta_color="off",
    )

    st.write("")

    if filtered_df.empty:
        st.info("Tidak ada transaksi pada kombinasi filter yang dipilih.")
    else:
        channel_summary = (
        filtered_df.groupby("channel_penjualan", as_index=False)
            .agg(
                transaksi=("order_id", "count"),
                penjualan=("total_penjualan", "sum"),
                biaya=("total_biaya", "sum"),
                profit=("profit", "sum"),
                order_rugi=("is_loss", "sum"),
                biaya_produksi=("biaya_produksi", "sum"),
                biaya_pengiriman=("biaya_pengiriman", "sum"),
                biaya_platform=("biaya_platform", "sum"),
                biaya_packing=("biaya_packing", "sum"),
            )
        )
        channel_summary["margin_persen"] = (
            channel_summary["profit"] / channel_summary["penjualan"] * 100
        )
        channel_summary = channel_summary.sort_values("penjualan", ascending=False)

        col_left, col_right = st.columns(2, gap="large")

        with col_left:
            st.subheader("Omzet vs Profit Bersih & Margin")
            fig_ch = make_subplots(specs=[[{"secondary_y": True}]])
            fig_ch.add_trace(
                go.Bar(
                    name="Omzet (Penjualan)",
                    x=channel_summary["channel_penjualan"],
                    y=channel_summary["penjualan"],
                    marker_color="#1E3A8A",
                    text=[format_rp_compact(v) for v in channel_summary["penjualan"]],
                    textposition="outside",
                ),
                secondary_y=False,
            )
            fig_ch.add_trace(
                go.Bar(
                    name="Profit Bersih",
                    x=channel_summary["channel_penjualan"],
                    y=channel_summary["profit"],
                    marker_color="#38BDF8",
                    text=[format_rp_compact(v) for v in channel_summary["profit"]],
                    textposition="outside",
                ),
                secondary_y=False,
            )
            fig_ch.add_trace(
                go.Scatter(
                    name="Margin (%)",
                    x=channel_summary["channel_penjualan"],
                    y=channel_summary["margin_persen"],
                    mode="lines+markers+text",
                    line=dict(color="#0F172A", width=3),
                    marker=dict(size=9, color="#0F172A"),
                    text=[f"{v:.1f}%" for v in channel_summary["margin_persen"]],
                    textposition="top center",
                ),
                secondary_y=True,
            )
            fig_ch.update_layout(
                template="plotly_white",
                barmode="group",
                height=420,
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                margin=dict(l=16, r=16, t=42, b=16),
            )
            fig_ch.update_yaxes(title_text="Rupiah", secondary_y=False, gridcolor="#E2E8F0")
            fig_ch.update_yaxes(title_text="Margin (%)", range=[0, 72], secondary_y=True, showgrid=False)
            st.plotly_chart(fig_ch, width="stretch")

        with col_right:
            st.subheader("Ke Mana Saja Uang Biaya Pergi?")
            cost_long = channel_summary.melt(
                id_vars="channel_penjualan",
                value_vars=["biaya_produksi", "biaya_pengiriman", "biaya_platform", "biaya_packing"],
                var_name="komponen",
                value_name="nilai",
            )
            komponen_labels = {
                "biaya_produksi": "Biaya Produksi",
                "biaya_pengiriman": "Ongkos Kirim",
                "biaya_platform": "Komisi Platform",
                "biaya_packing": "Biaya Packing",
            }
            cost_long["komponen"] = cost_long["komponen"].map(komponen_labels)
            fig_cost = px.bar(
                cost_long,
                x="channel_penjualan",
                y="nilai",
                color="komponen",
                barmode="stack",
                template="plotly_white",
                color_discrete_map={
                    "Biaya Produksi": "#1E3A8A",
                    "Ongkos Kirim": "#2563EB",
                    "Komisi Platform": "#38BDF8",
                    "Biaya Packing": "#94A3B8",
                },
                labels={"channel_penjualan": "Channel", "nilai": "Total Biaya (Rp)", "komponen": "Komponen"},
            )
            fig_cost.update_layout(
                height=420,
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                margin=dict(l=16, r=16, t=42, b=16),
                yaxis=dict(gridcolor="#E2E8F0"),
            )
            st.plotly_chart(fig_cost, width="stretch")

        st.subheader("Tabel Perbandingan Channel")
        display_ch = channel_summary[
        ["channel_penjualan", "transaksi", "penjualan", "biaya", "profit", "margin_persen", "order_rugi"]
            ].copy()
        display_ch.columns = [
            "Channel",
            "Transaksi",
            "Penjualan",
            "Total Biaya",
            "Profit Bersih",
            "Margin (%)",
            "Order Rugi",
            ]
        display_ch["Transaksi"] = display_ch["Transaksi"].map(lambda x: f"{x:,}".replace(",", "."))
        display_ch["Penjualan"] = display_ch["Penjualan"].map(format_rp_full)
        display_ch["Total Biaya"] = display_ch["Total Biaya"].map(format_rp_full)
        display_ch["Profit Bersih"] = display_ch["Profit Bersih"].map(format_rp_full)
        display_ch["Margin (%)"] = display_ch["Margin (%)"].map(lambda x: f"{x:.2f}%")
        display_ch["Order Rugi"] = display_ch["Order Rugi"].map(lambda x: f"{x:,}".replace(",", "."))
        st.dataframe(display_ch, use_container_width=True, hide_index=True)

        # Insight Dinamis Tab 1
        top_rev_row = channel_summary.iloc[0]
        best_margin_row = channel_summary.sort_values("margin_persen", ascending=False).iloc[0]
        worst_margin_row = channel_summary.sort_values("margin_persen", ascending=True).iloc[0]

        st.markdown(
            f"""
            <div class="insight-box">
                <div class="insight-title">💡 Apa Artinya untuk Bisnis?</div>
                <ul>
                    <li><b>Paham Beda Omzet vs Untung Asli:</b> <i>Omzet</i> adalah total uang yang masuk dari pembeli, sedangkan <i>Profit Bersih</i> adalah uang yang benar-benar tersisa setelah dipotong biaya produksi, ongkir, komisi platform, dan packing.</li>
                    <li><b>Perbandingan Saat Ini:</b> Penjualan terbesar datang dari <b>{top_rev_row['channel_penjualan']}</b> ({format_rp_compact(top_rev_row['penjualan'])}), namun margin paling tebal justru dipegang <b>{best_margin_row['channel_penjualan']}</b> (<b>{best_margin_row['margin_persen']:.2f}%</b>) dan paling tipis di <b>{worst_margin_row['channel_penjualan']}</b> (<b>{worst_margin_row['margin_persen']:.2f}%</b>).</li>
                    <li><b>Langkah Praktis:</b> Untuk channel online dengan margin lebih tipis, arahkan strategi promo ke <i>paket bundling</i> atau produk bernilai lebih tinggi supaya biaya tetap per pengiriman tidak memakan habis laba.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ==============================================================================
# TAB 2: ORDER RUGI & EFEK DISKON
# ==============================================================================
with tab2:
    st.markdown(
        """
        <div class="section-intro">
            <b>Tujuan tab ini:</b> Menemukan transaksi yang <i>kelihatan laku tapi sebenarnya bikin toko tekor</i>,
            sekaligus melihat seberapa cepat diskon menggerus keuntungan rata-rata.
        </div>
        """,
        unsafe_allow_html=True,
    )

    loss_df = filtered_df[filtered_df["is_loss"]].copy()
    loss_count = len(loss_df)
    loss_pct = (loss_count / len(filtered_df) * 100) if len(filtered_df) > 0 else 0.0
    total_loss_val = loss_df["profit"].sum()

    m1, m2, m3 = st.columns(3)
    m1.metric(
        "Jumlah Order Rugi",
        f"{loss_count:,}".replace(",", "."),
        f"{loss_pct:.2f}% dari transaksi" if loss_count > 0 else "Aman (0%)",
        delta_color="inverse" if loss_count > 0 else "off",
    )
    m2.metric(
        "Total Kerugian",
        format_rp_compact(total_loss_val),
        "Akumulasi profit minus" if loss_count > 0 else "Tidak ada kerugian",
        delta_color="inverse" if loss_count > 0 else "off",
    )
    if loss_count > 0:
        worst_row = loss_df.sort_values("profit").iloc[0]
        m3.metric(
            "Order Paling Rugi",
            format_rp_full(worst_row["profit"]),
            f"{worst_row['order_id']} • {worst_row['nama_produk']}",
            delta_color="inverse",
        )
    else:
        m3.metric("Order Paling Rugi", "Rp0", "Tidak ada transaksi rugi", delta_color="off")

    st.write("")

    col_a, col_b = st.columns(2, gap="large")

    with col_a:
        st.subheader("Top 10 Produk Penyumbang Kerugian")
        if loss_df.empty:
            st.info("Mantap! Tidak ada transaksi rugi pada filter yang sedang dipilih.")
        else:
            prod_loss = (
                loss_df.groupby(["nama_produk", "kategori"], as_index=False)
                .agg(order_rugi=("order_id", "count"), total_rugi=("profit", "sum"))
                .sort_values("total_rugi")
                .head(10)
            )
            prod_loss["rugi_abs"] = prod_loss["total_rugi"].abs()
            prod_loss_sorted = prod_loss.sort_values("rugi_abs", ascending=True)
            fig_loss_prod = px.bar(
                prod_loss_sorted,
                x="rugi_abs",
                y="nama_produk",
                orientation="h",
                template="plotly_white",
                color_discrete_sequence=["#DC2626"],  # Merah khusus karena merepresentasikan kerugian
                text=[
                    f"{int(o)} order ({format_rp_compact(r)})"
                    for o, r in zip(prod_loss_sorted["order_rugi"], prod_loss_sorted["total_rugi"])
                ],
                hover_data={"kategori": True, "rugi_abs": False},
                labels={"rugi_abs": "Total Kerugian (Rp)", "nama_produk": "Produk", "kategori": "Kategori"},
            )
            fig_loss_prod.update_traces(textposition="outside")
            fig_loss_prod.update_layout(
                height=420,
                showlegend=False,
                margin=dict(l=16, r=90, t=24, b=16),
                xaxis=dict(gridcolor="#E2E8F0"),
            )
            st.plotly_chart(fig_loss_prod, width="stretch")

    with col_b:
        st.subheader("Seberapa Besar Diskon Memakan Margin?")
        diskon_summary = (
            filtered_df.groupby("diskon_persen", as_index=False)
            .agg(
                transaksi=("order_id", "count"),
                avg_margin=("margin_persen", "mean"),
                order_rugi=("is_loss", "sum"),
            )
            .sort_values("diskon_persen")
        )
        diskon_summary["label_diskon"] = diskon_summary["diskon_persen"].map(lambda x: f"{x}%")
        # Biru untuk aman, merah hanya saat margin rata-rata turun di bawah 30% (zona waspada)
        bar_colors = [
            "#DC2626" if m < 30 else ("#38BDF8" if m < 40 else "#1E3A8A")
            for m in diskon_summary["avg_margin"]
        ]
        fig_disc = go.Figure(
            go.Bar(
                x=diskon_summary["label_diskon"],
                y=diskon_summary["avg_margin"],
                marker_color=bar_colors,
                text=[f"{v:.2f}%" for v in diskon_summary["avg_margin"]],
                textposition="outside",
            )
        )
        fig_disc.update_layout(
            template="plotly_white",
            height=420,
            xaxis_title="Level Diskon",
            yaxis_title="Rata-rata Margin (%)",
            yaxis=dict(range=[0, max(60, diskon_summary["avg_margin"].max() + 8)], gridcolor="#E2E8F0"),
            margin=dict(l=16, r=16, t=24, b=16),
        )
        st.plotly_chart(fig_disc, width="stretch")
        st.caption("Keterangan warna: **Biru tua** = margin tebal (≥40%), **Biru sky** = sedang (30–40%), **Merah** = zona tipis (<30%).")

    st.subheader("Performa Event Promo")
    promo_summary = (
        filtered_df.groupby("event_promo", as_index=False)
        .agg(
            transaksi=("order_id", "count"),
            penjualan=("total_penjualan", "sum"),
            profit=("profit", "sum"),
            order_rugi=("is_loss", "sum"),
        )
    )
    promo_summary["margin_persen"] = promo_summary["profit"] / promo_summary["penjualan"] * 100
    promo_summary = promo_summary.sort_values("penjualan", ascending=False)

    disp_promo = promo_summary.copy()
    disp_promo.columns = ["Event Promo", "Transaksi", "Penjualan", "Profit Bersih", "Order Rugi", "Margin (%)"]
    disp_promo["Transaksi"] = disp_promo["Transaksi"].map(lambda x: f"{x:,}".replace(",", "."))
    disp_promo["Penjualan"] = disp_promo["Penjualan"].map(format_rp_full)
    disp_promo["Profit Bersih"] = disp_promo["Profit Bersih"].map(format_rp_full)
    disp_promo["Order Rugi"] = disp_promo["Order Rugi"].map(lambda x: f"{x:,}".replace(",", "."))
    disp_promo["Margin (%)"] = disp_promo["Margin (%)"].map(lambda x: f"{x:.2f}%")
    st.dataframe(disp_promo, use_container_width=True, hide_index=True)

    st.subheader("Top 20 Transaksi Paling Rugi")
    if loss_df.empty:
        st.info("Tidak ada transaksi rugi pada filter yang dipilih.")
    else:
        top20_loss = (
            loss_df.sort_values("profit")
            .head(20)[
                [
                    "order_id",
                    "tanggal",
                    "channel_penjualan",
                    "nama_produk",
                    "kategori",
                    "qty",
                    "diskon_persen",
                    "total_penjualan",
                    "total_biaya",
                    "profit",
                    "margin_persen",
                ]
            ]
            .copy()
        )
        top20_loss.columns = [
            "Order ID",
            "Tanggal",
            "Channel",
            "Produk",
            "Kategori",
            "Qty",
            "Diskon",
            "Penjualan",
            "Total Biaya",
            "Profit / Rugi",
            "Margin (%)",
        ]
        top20_loss["Diskon"] = top20_loss["Diskon"].map(lambda x: f"{x}%")
        top20_loss["Penjualan"] = top20_loss["Penjualan"].map(format_rp_full)
        top20_loss["Total Biaya"] = top20_loss["Total Biaya"].map(format_rp_full)
        top20_loss["Profit / Rugi"] = top20_loss["Profit / Rugi"].map(format_rp_full)
        top20_loss["Margin (%)"] = top20_loss["Margin (%)"].map(lambda x: f"{x:.1f}%")
        st.dataframe(top20_loss, use_container_width=True, hide_index=True)

    # Insight Dinamis Tab 2
    if not loss_df.empty:
        top_loss_cat = loss_df["kategori"].value_counts().index[0]
        top_loss_cat_count = int(loss_df["kategori"].value_counts().iloc[0])
        top_loss_share = top_loss_cat_count / loss_count * 100
        loss_count_fmt = f"{loss_count:,}".replace(",", ".")
        cat_count_fmt = f"{top_loss_cat_count:,}".replace(",", ".")
        loss_insight_bullet = (
            f"<b>Sumber Kebocoran Utama:</b> Dari {loss_count_fmt} order rugi pada filter ini, "
            f"<b>{top_loss_cat}</b> menyumbang paling banyak ({cat_count_fmt} order atau <b>{top_loss_share:.1f}%</b>)."
        )
    else:
        loss_insight_bullet = "<b>Kondisi Aman:</b> Pada kombinasi filter ini tidak ditemukan transaksi yang merugi."

    st.markdown(
        f"""
        <div class="insight-box">
            <div class="insight-title">💡 Apa Artinya untuk Bisnis?</div>
            <ul>
                <li><b>Kok Bisa Jualan Malah Rugi?</b> Karena uang penjualan setelah dipotong diskon ternyata lebih kecil daripada gabungan <i>biaya produksi + ongkir + komisi platform + biaya packing</i>.</li>
                <li>{loss_insight_bullet}</li>
                <li><b>Tips Praktis untuk Tim Marketing:</b> Hindari diskon besar untuk barang murah yang dibeli satuan di marketplace. Jadikan produk tersebut paket <b>bundling</b> (isi beberapa item) atau pasang syarat minimal belanja agar ongkos kirim & packing tertutup.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ==============================================================================
# TAB 3: KALKULATOR UNTUNG / RUGI
# ==============================================================================
with tab3:
    st.markdown(
        """
        <div class="section-intro">
            <b>Tujuan tab ini:</b> Alat simulasi cepat sebelum kamu merilis promo. Cukup masukkan produk, platform, jumlah beli, dan diskon, maka
            langsung ketahuan transaksi itu bakal <b>untung atau boncos</b>.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="step-guide-box">
            <b>Cara Pakai (3 Langkah Cepat):</b><br>
            1️⃣ Pilih <b>produk</b> dan <b>channel online</b> tujuan promo (Shopee, Tokopedia, atau Website).<br>
            2️⃣ Atur <b>jumlah beli (Qty)</b> dan rencana <b>diskon (%)</b>.<br>
            3️⃣ Cek status <b>UNTUNG / RUGI</b> di sebelah kanan. Kalau rugi, ikuti saran jumlah pembelian minimum supaya aman.
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_in, col_out = st.columns([1, 1.4], gap="large")

    with col_in:
        prod_options = products_ref["nama_produk"].tolist()
        default_prod_idx = prod_options.index("Sticky Notes Lucu") if "Sticky Notes Lucu" in prod_options else 0
        selected_product_name = st.selectbox("Pilih Produk", options=prod_options, index=default_prod_idx)

        online_channels = ["Shopee", "Tokopedia", "Website"]
        selected_sim_channel = st.selectbox("Pilih Channel Online", options=online_channels, index=1)

        sim_qty = st.number_input("Jumlah Beli (Qty)", min_value=1, max_value=100, value=1, step=1)
        sim_diskon = st.slider("Diskon (%)", min_value=0, max_value=50, value=30, step=5)

        prod_row = products_ref[products_ref["nama_produk"] == selected_product_name].iloc[0]
        ch_row = channel_costs_ref[channel_costs_ref["channel_penjualan"] == selected_sim_channel].iloc[0]

        st.markdown(
            f"""
            <div class="insight-box" style="margin-top: 0.75rem;">
                <div class="insight-title">ℹ️ Info Dasar Produk</div>
                <b>Kategori:</b> {prod_row['kategori']}<br>
                <b>Harga Normal:</b> {format_rp_full(prod_row['harga_list'])} / unit<br>
                <b>Biaya Produksi:</b> {format_rp_full(prod_row['unit_prod_cost'])} / unit
            </div>
            """,
            unsafe_allow_html=True,
        )

    harga_jual_unit = prod_row["harga_list"] * (1 - sim_diskon / 100)
    sim_revenue = harga_jual_unit * sim_qty
    sim_prod_cost = prod_row["unit_prod_cost"] * sim_qty
    sim_shipping = ch_row["avg_shipping"]
    sim_platform = sim_revenue * ch_row["avg_platform_rate"]
    sim_packing = ch_row["avg_packing"]
    sim_total_cost = sim_prod_cost + sim_shipping + sim_platform + sim_packing
    sim_profit = sim_revenue - sim_total_cost
    sim_margin = (sim_profit / sim_revenue * 100) if sim_revenue > 0 else 0.0

    with col_out:
        if sim_profit >= 0:
            st.markdown(
                f'<div class="status-profit">✅ STATUS: UNTUNG | Estimasi Profit {format_rp_full(sim_profit)} '
                f'(Margin {sim_margin:.1f}%)</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<div class="status-loss">⚠️ STATUS: RUGI | Estimasi Rugi {format_rp_full(sim_profit)} '
                f'(Margin {sim_margin:.1f}%)</div>',
                unsafe_allow_html=True,
            )

        k1, k2, k3 = st.columns(3)
        k1.metric("Estimasi Omzet", format_rp_full(sim_revenue), "Setelah diskon", delta_color="off")
        k2.metric("Estimasi Total Biaya", format_rp_full(sim_total_cost), "Produksi + kirim + admin", delta_color="off")
        k3.metric(
            "Estimasi Profit Bersih",
            format_rp_full(sim_profit),
            f"Margin {sim_margin:.1f}%",
            delta_color="normal" if sim_profit >= 0 else "inverse",
        )

        breakdown_df = pd.DataFrame(
            {
                "Komponen": [
                    "Pendapatan Penjualan",
                    "Biaya Produksi",
                    "Rata-rata Ongkos Kirim",
                    f"Komisi Platform ({ch_row['avg_platform_rate']*100:.1f}%)",
                    "Rata-rata Biaya Packing",
                    "Estimasi Profit Bersih",
                ],
                "Nominal": [
                    sim_revenue,
                    -sim_prod_cost,
                    -sim_shipping,
                    -sim_platform,
                    -sim_packing,
                    sim_profit,
                ],
            }
        )
        breakdown_df["Nominal (Rp)"] = breakdown_df["Nominal"].map(format_rp_full)
        st.dataframe(breakdown_df[["Komponen", "Nominal (Rp)"]], use_container_width=True, hide_index=True)

        unit_contribution = harga_jual_unit * (1 - ch_row["avg_platform_rate"]) - prod_row["unit_prod_cost"]
        fixed_order_cost = sim_shipping + sim_packing
        status_word = "untung" if sim_profit >= 0 else "rugi"

        if unit_contribution > 0:
            min_qty = math.ceil(fixed_order_cost / unit_contribution)
            saran_text = (
                f"Agar tidak tekor, promo diskon <b>{sim_diskon}%</b> di <b>{selected_sim_channel}</b> sebaiknya mensyaratkan pembelian minimal <b>{min_qty} unit</b> dalam 1 transaksi."
                if sim_profit < 0
                else f"Skenario ini sudah aman di atas titik impas (minimal <b>{min_qty} unit</b> per order)."
            )
        else:
            saran_text = (
                f"<span class='kpi-danger'>Peringatan:</span> Pada diskon <b>{sim_diskon}%</b>, harga jual bersih per unit sudah lebih rendah dari biaya produksi. Promo ini akan tetap rugi berapa pun jumlah pembeliannya."
            )

        st.markdown(
            f"""
            <div class="insight-box">
                <div class="insight-title">💡 Kesimpulan Cepat</div>
                Jika kamu menjual <b>{selected_product_name}</b> di <b>{selected_sim_channel}</b> dengan diskon <b>{sim_diskon}%</b> dan qty <b>{sim_qty}</b>,
                transaksi ini diperkirakan <b>{status_word} {format_rp_full(abs(sim_profit))}</b> (margin <b>{sim_margin:.1f}%</b>).<br><br>
                {saran_text}
            </div>
            """,
            unsafe_allow_html=True,
        )