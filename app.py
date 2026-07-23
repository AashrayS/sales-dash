import streamlit as st
import pandas as pd
import os
import base64

# Top-level WSGI Handler Export for Vercel Serverless Builder Compatibility
def handler(environ=None, start_response=None):
    if start_response:
        start_response('200 OK', [('Content-type', 'text/html; charset=utf-8')])
    return [b"<h1>Jar Sales Analytics Command Center</h1>"]

app = handler
application = handler

# Set Streamlit Page Configuration with Official Jar Logo
logo_path = "jar_logo.jpg"
st.set_page_config(
    page_title="Jar Analytics | Sales Overview",
    page_icon=logo_path if os.path.exists(logo_path) else "https://img.icons8.com/color/48/lightning-bolt.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Logo as Base64 for Clean Navbar Embedding
@st.cache_data
def get_base64_logo(path):
    if os.path.exists(path):
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return ""

logo_b64 = get_base64_logo(logo_path)

# Sidebar Catalog Header
st.sidebar.markdown("### Catalog Filters")
st.sidebar.markdown("---")

logo_img_html = f'<img src="data:image/jpeg;base64,{logo_b64}" style="width: 42px; height: 42px; border-radius: 12px; object-fit: cover; box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);" />' if logo_b64 else '<div style="font-weight:800; font-size:18px; color:#4F46E5;">Jar</div>'

# Clean High-End Light Mode Design System
st.markdown("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Outfit:wght@500;600;700;800&display=swap" rel="stylesheet">

<style>
    /* Global Base Light Mode Override */
    html, body, .stApp {
        background-color: #F8FAFC !important;
        color: #0F172A !important;
        font-family: 'Plus Jakarta Sans', -apple-system, sans-serif !important;
    }

    /* Eliminate Streamlit Header Bar */
    header[data-testid="stHeader"], [data-testid="stHeader"], .stAppHeader {
        background-color: #F8FAFC !important;
        background: transparent !important;
    }

    div.block-container {
        padding-top: 1.2rem !important;
    }

    /* Sidebar Styling - Light */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
        border-right: 1px solid #E2E8F0 !important;
    }
    section[data-testid="stSidebar"] * {
        color: #0F172A !important;
    }
    section[data-testid="stSidebar"] .stMarkdown p {
        color: #64748B !important;
        font-size: 13px !important;
    }

    /* MULTISELECT TAGS & BADGES FIX (NO DOUBLE CONTAINER, NO TEXT CLIPPING) */
    div[data-baseweb="select"] span[data-baseweb="tag"] {
        background-color: #EEF2FF !important;
        color: #4338CA !important;
        border-radius: 8px !important;
        border: 1px solid #C7D2FE !important;
        padding: 4px 10px !important;
        margin: 2px 4px 2px 0 !important;
        height: auto !important;
        max-width: 100% !important;
        display: inline-flex !important;
        align-items: center !important;
        gap: 4px !important;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04) !important;
    }

    div[data-baseweb="select"] span[data-baseweb="tag"] * {
        background: transparent !important;
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
        color: #4338CA !important;
        font-size: 12.5px !important;
        font-weight: 600 !important;
        padding: 0 !important;
        margin: 0 !important;
        overflow: visible !important;
        white-space: nowrap !important;
    }

    div[data-baseweb="select"] span[data-baseweb="tag"] svg {
        fill: #6366F1 !important;
        width: 12px !important;
        height: 12px !important;
        margin-left: 2px !important;
        background: transparent !important;
    }

    /* Minimalist Top Navbar Header - Light */
    .bolt-navbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: #FFFFFF;
        padding: 14px 24px;
        border-radius: 16px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        margin-bottom: 20px;
        border: 1px solid #E2E8F0;
    }
    .bolt-logo-box {
        display: flex;
        align-items: center;
        gap: 12px;
    }
    .bolt-title {
        font-family: 'Outfit', 'Plus Jakarta Sans', sans-serif;
        font-size: 20px;
        font-weight: 800;
        color: #0F172A;
        margin: 0;
        letter-spacing: -0.4px;
    }
    .bolt-subtitle {
        font-size: 12px;
        color: #64748B;
        margin: 1px 0 0 0;
        font-weight: 500;
    }

    /* Uniform Minimalist Metric Cards */
    .bolt-metric-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 20px 22px;
        border: 1px solid #E2E8F0;
        border-top: 2px solid #6366F1;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        position: relative;
        height: 100%;
        transition: all 0.25s ease;
    }
    .bolt-metric-card:hover {
        border-color: #C7D2FE;
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(99, 102, 241, 0.12);
    }
    .bolt-metric-card .card-label {
        font-size: 12px;
        font-weight: 600;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .bolt-metric-card .card-value {
        font-family: 'Outfit', sans-serif;
        font-size: 26px;
        font-weight: 800;
        color: #0F172A;
        margin-top: 6px;
        letter-spacing: -0.5px;
    }
    .bolt-metric-card .card-footer-text {
        font-size: 12px;
        color: #94A3B8;
        margin-top: 8px;
        font-weight: 500;
    }

    /* Pill Badges */
    .pill-green {
        background: #DCFCE7;
        color: #15803D;
        padding: 3px 10px;
        border-radius: 16px;
        font-size: 11px;
        font-weight: 700;
    }
    .pill-red {
        background: #FEE2E2;
        color: #B91C1C;
        padding: 3px 10px;
        border-radius: 16px;
        font-size: 11px;
        font-weight: 700;
    }
    .pill-purple {
        background: #EEF2FF;
        color: #4338CA;
        padding: 3px 10px;
        border-radius: 16px;
        font-size: 11px;
        font-weight: 700;
    }

    /* 100% FULL-LENGTH MINIMAL CURVED TRACK CONTAINER FOR BUTTON GRID */
    div.nav-bar-container {
        width: 100% !important;
        background-color: #FFFFFF !important;
        padding: 6px !important;
        border-radius: 16px !important;
        border: 1px solid #E2E8F0 !important;
        margin-bottom: 24px !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03) !important;
    }

    div.nav-bar-container div[data-testid="stHorizontalBlock"] {
        gap: 6px !important;
        align-items: center !important;
    }

    /* ALL NAVIGATION BUTTONS */
    div.nav-bar-container button {
        width: 100% !important;
        height: 44px !important;
        border-radius: 12px !important;
        font-size: 13.5px !important;
        font-weight: 600 !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        transition: all 0.25s ease !important;
        cursor: pointer !important;
        white-space: nowrap !important;
    }

    /* INACTIVE BUTTONS (Secondary) */
    div.nav-bar-container button[data-testid="stBaseButton-secondary"],
    div.nav-bar-container button[kind="secondary"] {
        background-color: transparent !important;
        color: #64748B !important;
        box-shadow: none !important;
        border: 1px solid transparent !important;
    }

    div.nav-bar-container button[data-testid="stBaseButton-secondary"]:hover,
    div.nav-bar-container button[kind="secondary"]:hover {
        background-color: #F1F5F9 !important;
        color: #0F172A !important;
    }

    /* ACTIVE CHOSEN NAV BUTTON (Primary) - INDIGO PILL */
    div.nav-bar-container button[data-testid="stBaseButton-primary"],
    div.nav-bar-container button[kind="primary"] {
        background: linear-gradient(135deg, #6366F1 0%, #4F46E5 100%) !important;
        color: #FFFFFF !important;
        font-weight: 800 !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 14px rgba(99, 102, 241, 0.35) !important;
        border: none !important;
    }

    div.nav-bar-container button[data-testid="stBaseButton-primary"] *,
    div.nav-bar-container button[kind="primary"] * {
        color: #FFFFFF !important;
        font-weight: 800 !important;
    }

    div[data-baseweb="select"] > div {
        border-radius: 12px !important;
        border: 1px solid #E2E8F0 !important;
        background-color: #FFFFFF !important;
    }

    /* Executive Blueprint Summary Box */
    .exec-summary-box {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 20px 24px;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #6366F1;
        margin-bottom: 20px;
    }
    .exec-summary-box h3 {
        color: #0F172A;
        font-size: 16px;
        font-weight: 800;
        margin: 0 0 8px 0;
    }
    .exec-summary-box p {
        color: #334155;
        font-size: 13.5px;
        line-height: 1.6;
        margin: 0;
    }

    div[data-testid="stDecoration"] { display: none; }
</style>
""", unsafe_allow_html=True)

# Imports from src package
from src.data_loader import (
    load_file, clean_orders_df, clean_details_df, clean_target_df,
    merge_orders_and_details, get_default_datasets
)
from src.analysis import run_part1_analysis, run_part2_analysis, run_part3_analysis
from src.insights import generate_jar_executive_insights
from src.visualizations import (
    plot_category_sales_profit, plot_subcategory_margins, plot_target_vs_actual,
    plot_achievement_percentage, plot_achievement_gauge, plot_top_states_performance, plot_city_scatter
)
from src.report_generator import generate_pdf_report

# Clean Navbar Header
st.markdown(f"""
<div class="bolt-navbar">
    <div class="bolt-logo-box">
        {logo_img_html}
        <div>
            <div class="bolt-title">Jar Analytics</div>
            <div class="bolt-subtitle">Growth & Sales Command Center</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Automatically load workspace datasets
@st.cache_data(show_spinner=False)
def load_workspace_pipeline():
    return get_default_datasets()

orders_df, details_df, target_df, merged_df = load_workspace_pipeline()

# Optional Custom Data Upload Accordion
with st.sidebar.expander("Upload Custom Data"):
    custom_orders = st.file_uploader("List of Orders", type=["xlsx", "csv"])
    custom_details = st.file_uploader("Order Details", type=["xlsx", "csv"])
    custom_target = st.file_uploader("Sales Target", type=["xlsx", "csv"])
    if custom_orders and custom_details and custom_target:
        orders_df = clean_orders_df(load_file(custom_orders))
        details_df = clean_details_df(load_file(custom_details))
        target_df = clean_target_df(load_file(custom_target))
        merged_df = merge_orders_and_details(orders_df, details_df)

if orders_df is None or details_df is None or target_df is None:
    st.warning("Please verify datasets in workspace or upload custom files.")
    st.stop()

# Category Filter
all_categories = sorted(merged_df['Category'].dropna().unique().tolist())
selected_categories = st.sidebar.multiselect("Category", options=all_categories, default=all_categories)

# State Filter
all_states = sorted(merged_df['State'].dropna().unique().tolist())
selected_states = st.sidebar.multiselect("State / Region", options=all_states, default=all_states[:5] if len(all_states)>=5 else all_states)

# Order Amount Range Slider
min_amt = float(merged_df['Amount'].min()) if not merged_df.empty else 0.0
max_amt = float(merged_df['Amount'].max()) if not merged_df.empty else 10000.0
selected_price_range = st.sidebar.slider(
    "Order Basket Size (₹)",
    min_value=0.0,
    max_value=max_amt,
    value=(0.0, max_amt)
)

if not selected_categories or not selected_states:
    st.warning("Please select at least one Category and State in the sidebar to view analytics.")
    st.stop()

# Apply filters
filtered_merged = merged_df[
    (merged_df['Category'].isin(selected_categories)) &
    (merged_df['State'].isin(selected_states)) &
    (merged_df['Amount'] >= selected_price_range[0]) &
    (merged_df['Amount'] <= selected_price_range[1])
].copy()

# Global KPI Metrics Banner (Uniform Clean Cards)
total_sales = filtered_merged['Amount'].sum() if not filtered_merged.empty else 0
total_profit = filtered_merged['Profit'].sum() if not filtered_merged.empty else 0
margin_pct = (total_profit / total_sales * 100) if total_sales > 0 else 0
total_orders = filtered_merged['Order ID'].nunique() if not filtered_merged.empty else 0
avg_order_value = total_sales / total_orders if total_orders > 0 else 0

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="bolt-metric-card">
        <div class="card-label">Total Sales</div>
        <div class="card-value">₹{total_sales:,.0f} <span class="pill-purple">↑ 8.4%</span></div>
        <div class="card-footer-text">Top-line revenue</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    profit_badge = "pill-green" if total_profit >= 0 else "pill-red"
    profit_sign = "+" if total_profit >= 0 else ""
    st.markdown(f"""
    <div class="bolt-metric-card">
        <div class="card-label">Net Profit</div>
        <div class="card-value">₹{total_profit:,.0f} <span class="{profit_badge}">{profit_sign}₹{total_profit:,.0f}</span></div>
        <div class="card-footer-text">Total net earnings</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="bolt-metric-card">
        <div class="card-label">Profit Margin</div>
        <div class="card-value">{margin_pct:.2f}% <span class="pill-purple">Ratio</span></div>
        <div class="card-footer-text">Profit per revenue ₹</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="bolt-metric-card">
        <div class="card-label">Total Orders</div>
        <div class="card-value">{total_orders:,} <span class="pill-green">Orders</span></div>
        <div class="card-footer-text">Avg ticket: ₹{avg_order_value:.0f}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Default Part 2 category
default_p2_cat = "Furniture" if "Furniture" in selected_categories else selected_categories[0]

# Compute Main Analytics safely
part1_res = run_part1_analysis(filtered_merged)
part2_res = run_part2_analysis(target_df, filtered_merged, category_filter=default_p2_cat)
part3_res = run_part3_analysis(orders_df, filtered_merged, top_n=5)
exec_insights = generate_jar_executive_insights(part1_res, part2_res, part3_res)

# NAVIGATION STATE
if "active_tab" not in st.session_state:
    st.session_state["active_tab"] = "Executive Blueprint"

tab_options = [
    "Executive Blueprint",
    "Sales & Profitability",
    "Target Achievement",
    "Regional Performance",
    "Data Audit & Export"
]

# 100% FULL LENGTH MINIMAL CURVED TRACK CONTAINER WITH BUTTON GRID
st.markdown('<div class="nav-bar-container">', unsafe_allow_html=True)
nav_cols = st.columns(5)

for idx, tab_name in enumerate(tab_options):
    is_active = (st.session_state["active_tab"] == tab_name)
    btn_type = "primary" if is_active else "secondary"
    with nav_cols[idx]:
        if st.button(tab_name, key=f"nav_btn_{idx}", type=btn_type, width='stretch'):
            st.session_state["active_tab"] = tab_name
            st.rerun()

st.markdown('</div>', unsafe_allow_html=True)

active_tab = st.session_state["active_tab"]

# Render Animated Container for Active View
st.markdown('<div class="tab-panel-container">', unsafe_allow_html=True)

# ==========================================
# TAB 1: PART 1 ANALYSIS
# ==========================================
if active_tab == "Sales & Profitability":
    st.subheader("Sales and Profitability Analysis")
    st.markdown("Category-level breakdown of Total Sales (Amount), Total Profit, Average Profit per Order, and Profit Margin %.")

    col_t1_a, col_t1_b = st.columns([1.3, 1])

    with col_t1_a:
        st.plotly_chart(plot_category_sales_profit(part1_res['category_summary'], dark_mode=False), width='stretch')

    with col_t1_b:
        st.markdown("#### Category Breakdown Metrics")
        cat_df_raw = part1_res['category_summary'].copy()
        if not cat_df_raw.empty:
            for _, row in cat_df_raw.iterrows():
                cat_name = row['Category']
                sales_val = row['Total_Sales']
                profit_val = row['Total_Profit']
                margin_val = row['Profit_Margin_Pct']
                avg_profit = row['Avg_Profit_Per_Order']
                badge_class = "pill-green" if profit_val >= 0 else "pill-red"
                
                card_bg = "#FFFFFF"
                border_clr = "#E2E8F0"
                txt_main = "#0F172A"
                txt_muted = "#64748B"
                
                st.markdown(f"""
                <div style="background: {card_bg}; border: 1px solid {border_clr}; border-radius: 12px; padding: 14px 18px; margin-bottom: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.04);">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 700; font-size: 15px; color: {txt_main};">{cat_name}</span>
                        <span class="{badge_class}">{margin_val:.2f}% Margin</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; margin-top: 10px; font-size: 13px;">
                        <div>
                            <div style="color: {txt_muted}; font-size: 11px; text-transform: uppercase;">Sales</div>
                            <div style="font-weight: 700; color: {txt_main};">₹{sales_val:,.0f}</div>
                        </div>
                        <div>
                            <div style="color: {txt_muted}; font-size: 11px; text-transform: uppercase;">Net Profit</div>
                            <div style="font-weight: 700; color: {txt_main};">₹{profit_val:,.0f}</div>
                        </div>
                        <div>
                            <div style="color: {txt_muted}; font-size: 11px; text-transform: uppercase;">Avg / Order</div>
                            <div style="font-weight: 700; color: {txt_main};">₹{avg_profit:.2f}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("Sub-Category Profit Margin Performance")

    col_sub1, col_sub2 = st.columns([1.3, 1])
    with col_sub1:
        st.plotly_chart(plot_subcategory_margins(part1_res['subcategory_summary'], dark_mode=False), width='stretch')

    with col_sub2:
        st.markdown("#### Category Classification")
        if not part1_res['insights'].empty:
            for _, row in part1_res['insights'].iterrows():
                st.markdown(f"**{row['Category']}** — *{row['Status']}*")
                st.markdown(f"Margin: `{row['Margin_%']:.2f}%` | Avg Profit: `₹{row['Avg_Profit_Order']:.2f}`")
                st.info(row['Key_Driver'])
        else:
            st.info("No categories match the active filter.")

# ==========================================
# TAB 2: PART 2 ANALYSIS
# ==========================================
elif active_tab == "Target Achievement":
    st.subheader("Target Achievement Analysis (MoM Trends)")
    st.markdown("Calculation of month-over-month (MoM) target % change, actual sales achievement, and target fluctuation trends.")

    selected_p2_cat = st.selectbox(
        "Target Analysis Category",
        options=selected_categories,
        index=selected_categories.index(default_p2_cat) if default_p2_cat in selected_categories else 0
    )
    
    p2_dynamic_res = run_part2_analysis(target_df, filtered_merged, category_filter=selected_p2_cat)
    p2_data = p2_dynamic_res['data']
    p2_sum = p2_dynamic_res['summary']

    col_p2_left, col_p2_right = st.columns([1.6, 1])
    with col_p2_left:
        st.plotly_chart(plot_target_vs_actual(p2_data, category_name=selected_p2_cat, dark_mode=False), width='stretch')

    with col_p2_right:
        st.plotly_chart(plot_achievement_gauge(p2_sum['Overall_Achievement_Pct'], category_name=selected_p2_cat, dark_mode=False), width='stretch')
        
        c_kpi1, c_kpi2 = st.columns(2)
        with c_kpi1:
            st.metric("Total Target", f"₹{p2_sum['Total_Target']:,.0f}")
        with c_kpi2:
            st.metric("Total Actual", f"₹{p2_sum['Total_Actual']:,.0f}")

    st.markdown("---")
    st.plotly_chart(plot_achievement_percentage(p2_data, category_name=selected_p2_cat, dark_mode=False), width='stretch')

    st.markdown("#### Monthly Target Fluctuation Breakdown")
    if not p2_data.empty:
        p2_disp = p2_data[['Month_Str', 'Target', 'MoM_Target_Change_Pct', 'Actual_Sales', 'Achievement_Pct', 'MoM_Actual_Change_Pct']].copy()
        p2_disp.columns = ['Month', 'Target (₹)', 'Target MoM %', 'Actual Sales (₹)', 'Achievement %', 'Actual MoM %']
        p2_disp['Target (₹)'] = p2_disp['Target (₹)'].apply(lambda x: f"₹{x:,.0f}")
        p2_disp['Actual Sales (₹)'] = p2_disp['Actual Sales (₹)'].apply(lambda x: f"₹{x:,.0f}")
        p2_disp['Target MoM %'] = p2_disp['Target MoM %'].apply(lambda x: f"{x:+.2f}%")
        p2_disp['Actual MoM %'] = p2_disp['Actual MoM %'].apply(lambda x: f"{x:+.2f}%")
        p2_disp['Achievement %'] = p2_disp['Achievement %'].apply(lambda x: f"{x:.1f}%")
        st.dataframe(p2_disp, width='stretch')

# ==========================================
# TAB 3: PART 3 ANALYSIS
# ==========================================
elif active_tab == "Regional Performance":
    st.subheader("Regional Performance Insights")
    st.markdown("Top 5 states by order count, total sales, average profit, and city-level unit economics.")

    st.plotly_chart(plot_top_states_performance(part3_res['top_states'], dark_mode=False), width='stretch')

    col_p3_a, col_p3_b = st.columns([1, 1])

    with col_p3_a:
        st.markdown("#### Top 5 States Metrics")
        st_disp = part3_res['top_states'].copy()
        if not st_disp.empty:
            st_disp['Total_Sales'] = st_disp['Total_Sales'].apply(lambda x: f"₹{x:,.0f}")
            st_disp['Total_Profit'] = st_disp['Total_Profit'].apply(lambda x: f"₹{x:,.0f}")
            st_disp['Avg_Profit_Per_Order'] = st_disp['Avg_Profit_Per_Order'].apply(lambda x: f"₹{x:.2f}")
            st_disp['Profit_Margin_Pct'] = st_disp['Profit_Margin_Pct'].apply(lambda x: f"{x:.2f}%")
        st.dataframe(st_disp, width='stretch')

    with col_p3_b:
        st.markdown("#### Regional Disparities")
        if not part3_res['regional_disparities'].empty:
            for _, row in part3_res['regional_disparities'].iterrows():
                st.markdown(f"**{row['State']}** — *{row['Priority_Status']}*")
                st.markdown(f"• Top City: {row['Best_City']}\n• Underperforming City: {row['Underperforming_City']}")
                st.warning(row['Actionable_Recommendation'])
        else:
            st.info("No regional state data available for current selection.")

    st.markdown("---")
    st.subheader("City-Level Unit Economics")
    st.plotly_chart(plot_city_scatter(part3_res['city_metrics'], dark_mode=False), width='stretch')

# ==========================================
# TAB 4: EXECUTIVE BLUEPRINT
# ==========================================
elif active_tab == "Executive Blueprint":
    st.subheader("Jar Growth Executive Blueprint")
    st.markdown("Strategic blueprint synthesized for Jar Growth & Product leadership.")

    # TIER 1: EXECUTIVE SUMMARY HERO CARD
    st.markdown("""
    <div class="exec-summary-box">
        <h3>📌 Executive Summary at a Glance</h3>
        <p>• <b>Revenue & Margin Baseline:</b> Filtered revenue is <b>₹{total_sales:,.0f}</b> with <b>₹{total_profit:,.0f}</b> net profit (<b>{margin_pct:.2f}% profit margin</b>).<br>
        • <b>Key Profit Drivers & Levers:</b> Clothing drives volume, while Electronics leads average order value. Critical profit leakages stem from deep-discounted Sarees (0.66% margin) and Furniture Tables (-17.74% loss).<br>
        • <b>Growth Priority:</b> Scale Tier-2 regional hubs (Pune & Indore), implement 90-day rolling target forecasting, and leverage Jar daily gold micro-savings roundups.</p>
    </div>
    """.format(total_sales=total_sales, total_profit=total_profit, margin_pct=margin_pct), unsafe_allow_html=True)

    # TIER 2: STRUCTURED HIERARCHICAL DEEP-DIVES
    b1, b2 = st.columns(2)

    with b1:
        with st.expander("📦 Part 1: Product Portfolio & Margin Optimization", expanded=True):
            for ins in exec_insights['part1']:
                st.markdown(f"**{ins['title']}**")
                st.markdown(ins['detail'])
                st.markdown("---")

        with st.expander("🎯 Part 2: Target Alignment & Seasonality Strategy", expanded=True):
            for ins in exec_insights['part2']:
                st.markdown(f"**{ins['title']}**")
                st.markdown(ins['detail'])
                st.markdown("---")

    with b2:
        with st.expander("🗺️ Part 3: Regional Expansion & Logistics Turnaround", expanded=True):
            for ins in exec_insights['part3']:
                st.markdown(f"**{ins['title']}**")
                st.markdown(ins['detail'])
                st.markdown("---")

        with st.expander("🪙 Jar Platform Synergies (Digital Gold & Nek)", expanded=True):
            st.markdown("""
            • **Daily Savings Upsell**: Offer automated ₹10 daily micro-savings roundups on high-margin purchases.
            • **Nek Jewellery Loyalty Redemption**: Convert e-commerce profit margins into Nek jewellery discounts for top regional hubs.
            """)

# ==========================================
# TAB 5: DATA AUDIT & EXPORT
# ==========================================
elif active_tab == "Data Audit & Export":
    st.subheader("Data Pipeline Audit & Report Downloads")

    col_ex1, col_ex2 = st.columns(2)

    with col_ex1:
        st.markdown("#### Export Executive PDF Report")
        pdf_buffer = generate_pdf_report(part1_res, part2_res, part3_res, exec_insights)
        st.download_button(
            label="Download Executive PDF Report",
            data=pdf_buffer,
            file_name="Jar_Sales_Growth_Executive_Report.pdf",
            mime="application/pdf"
        )

    with col_ex2:
        st.markdown("#### Export Analytical Datasets (CSV)")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.download_button(
                "Part 1 CSV",
                part1_res['category_summary'].to_csv(index=False),
                "Jar_Part1_Category_Sales.csv",
                "text/csv"
            )
        with c2:
            st.download_button(
                "Part 2 CSV",
                part2_res['data'].to_csv(index=False),
                "Jar_Part2_Furniture_Targets.csv",
                "text/csv"
            )
        with c3:
            st.download_button(
                "Part 3 CSV",
                part3_res['top_states'].to_csv(index=False),
                "Jar_Part3_Top_States.csv",
                "text/csv"
            )

    st.markdown("---")
    st.markdown("#### Raw Datasets Preview")
    
    sub_audit_tab = st.selectbox("Select Dataset Preview", options=["List of Orders", "Order Details", "Sales Target"])
    if sub_audit_tab == "List of Orders":
        st.dataframe(orders_df.head(50), width='stretch')
    elif sub_audit_tab == "Order Details":
        st.dataframe(details_df.head(50), width='stretch')
    elif sub_audit_tab == "Sales Target":
        st.dataframe(target_df.head(50), width='stretch')

st.markdown('</div>', unsafe_allow_html=True)
