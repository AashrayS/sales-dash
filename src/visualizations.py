import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Boltshift Color Palette
BOLT_PURPLE = "#6366F1"
BOLT_PURPLE_DARK = "#818CF8"
BOLT_GOLD = "#F59E0B"
BOLT_BLUE = "#38BDF8"
BOLT_GREEN = "#34D399"
BOLT_RED = "#F87171"

def get_boltshift_layout_template(dark_mode=False):
    bg_color = "rgba(0,0,0,0)"
    text_color = "#F8FAFC" if dark_mode else "#0F172A"
    muted_color = "#94A3B8" if dark_mode else "#64748B"
    grid_color = "rgba(51, 65, 85, 0.4)" if dark_mode else "rgba(226, 232, 240, 0.8)"
    border_color = "rgba(51, 65, 85, 0.6)" if dark_mode else "#E2E8F0"

    return dict(
        paper_bgcolor=bg_color,
        plot_bgcolor=bg_color,
        font=dict(family="'Plus Jakarta Sans', -apple-system, sans-serif", color=text_color, size=12),
        xaxis=dict(
            gridcolor=grid_color,
            zerolinecolor=border_color,
            showline=False,
            tickfont=dict(color=muted_color, size=11)
        ),
        yaxis=dict(
            gridcolor=grid_color,
            zerolinecolor=border_color,
            showline=False,
            tickfont=dict(color=muted_color, size=11)
        ),
        legend=dict(
            bgcolor="rgba(15, 23, 42, 0.6)" if dark_mode else "rgba(255, 255, 255, 0.8)",
            bordercolor=border_color,
            borderwidth=1,
            font=dict(color=text_color, size=11)
        ),
        margin=dict(l=35, r=35, t=45, b=35)
    )

def create_empty_fig(title_text="No Data Available", dark_mode=False):
    text_color = "#FFFFFF" if dark_mode else "#0F172A"
    muted_color = "#A1A1AA" if dark_mode else "#64748B"
    
    fig = go.Figure()
    fig.add_annotation(
        text="No data matching current filter selection",
        xref="paper", yref="paper",
        x=0.5, y=0.5, showarrow=False,
        font=dict(size=13, color=muted_color)
    )
    layout = get_boltshift_layout_template(dark_mode=dark_mode)
    layout['title'] = dict(text=f"<b>{title_text}</b>", font=dict(size=14, color=text_color))
    fig.update_layout(layout)
    return fig

def plot_category_sales_profit(cat_summary, dark_mode=False):
    if cat_summary is None or cat_summary.empty:
        return create_empty_fig("Sales & Profit by Category", dark_mode=dark_mode)

    text_color = "#FFFFFF" if dark_mode else "#0F172A"
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=cat_summary['Category'],
        y=cat_summary['Total_Sales'],
        name="Total Sales (₹)",
        marker=dict(color=BOLT_PURPLE, cornerradius=8),
        text=[f"₹{val:,.0f}" for val in cat_summary['Total_Sales']],
        textposition="outside",
        textfont=dict(size=11, color=text_color)
    ))
    
    fig.add_trace(go.Bar(
        x=cat_summary['Category'],
        y=cat_summary['Total_Profit'],
        name="Total Profit (₹)",
        marker=dict(color=BOLT_GOLD, cornerradius=8),
        text=[f"₹{val:,.0f}" for val in cat_summary['Total_Profit']],
        textposition="outside",
        textfont=dict(size=11, color=text_color)
    ))

    layout = get_boltshift_layout_template(dark_mode=dark_mode)
    layout['title'] = dict(text="<b>Sales & Profitability Overview by Category</b>", font=dict(size=14, color=text_color))
    layout['barmode'] = 'group'
    layout['yaxis']['title'] = "Amount (₹)"
    
    fig.update_layout(layout)
    return fig

def plot_subcategory_margins(sub_summary, dark_mode=False):
    if sub_summary is None or sub_summary.empty:
        return create_empty_fig("Sub-Category Profit Margins", dark_mode=dark_mode)

    text_color = "#FFFFFF" if dark_mode else "#0F172A"
    df_sorted = sub_summary.sort_values(by='Profit_Margin_Pct', ascending=True).copy()
    colors = [BOLT_GREEN if val >= 0 else BOLT_RED for val in df_sorted['Profit_Margin_Pct']]

    fig = go.Figure(go.Bar(
        x=df_sorted['Profit_Margin_Pct'],
        y=df_sorted['Sub-Category'],
        orientation='h',
        marker=dict(color=colors, cornerradius=6),
        text=[f"{val:.1f}%" for val in df_sorted['Profit_Margin_Pct']],
        textposition="outside",
        textfont=dict(size=10, color=text_color)
    ))

    layout = get_boltshift_layout_template(dark_mode=dark_mode)
    layout['title'] = dict(text="<b>Sub-Category Profit Margin (%) Performance</b>", font=dict(size=14, color=text_color))
    layout['xaxis']['title'] = "Profit Margin (%)"
    
    fig.update_layout(layout)
    return fig

def plot_target_vs_actual(p2_data, category_name="Furniture", dark_mode=False):
    if p2_data is None or p2_data.empty:
        return create_empty_fig(f"{category_name} Target vs Actual", dark_mode=dark_mode)

    text_color = "#FFFFFF" if dark_mode else "#0F172A"
    target_bar_color = "#27272A" if dark_mode else "#F1F5F9"

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=p2_data['Month_Str'],
        y=p2_data['Target'],
        name="Sales Target (₹)",
        marker=dict(color=target_bar_color, cornerradius=8),
        hoverinfo="x+y"
    ))

    fig.add_trace(go.Scatter(
        x=p2_data['Month_Str'],
        y=p2_data['Actual_Sales'],
        name="Actual Sales (₹)",
        mode="lines+markers",
        line=dict(color=BOLT_PURPLE, width=3.5),
        marker=dict(size=7, color=BOLT_PURPLE_DARK, symbol="circle")
    ))

    layout = get_boltshift_layout_template(dark_mode=dark_mode)
    layout['title'] = dict(text=f"<b>{category_name} Monthly Target vs Actual Sales</b>", font=dict(size=14, color=text_color))
    layout['yaxis']['title'] = "Sales Amount (₹)"
    
    fig.update_layout(layout)
    return fig

def plot_achievement_gauge(achievement_pct, category_name="Furniture", dark_mode=False):
    text_color = "#FFFFFF" if dark_mode else "#0F172A"
    muted_color = "#A1A1AA" if dark_mode else "#64748B"
    bg_gauge = "#27272A" if dark_mode else "#FEF3C7"

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=achievement_pct,
        number={'suffix': "%", 'font': {'size': 30, 'color': text_color, 'family': 'Plus Jakarta Sans'}},
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': f"<b>{category_name} Achievement Rate</b>", 'font': {'size': 13, 'color': muted_color}},
        gauge={
            'axis': {'range': [None, 150], 'tickwidth': 1, 'tickcolor': muted_color},
            'bar': {'color': BOLT_GOLD, 'thickness': 0.75},
            'bgcolor': bg_gauge,
            'borderwidth': 0,
            'steps': [
                {'range': [0, 60], 'color': '#7F1D1D' if dark_mode else '#FEE2E2'},
                {'range': [60, 100], 'color': '#312E81' if dark_mode else '#E0E7FF'},
                {'range': [100, 150], 'color': '#064E3B' if dark_mode else '#D1FAE5'}
            ],
            'threshold': {
                'line': {'color': BOLT_PURPLE, 'width': 3},
                'thickness': 0.8,
                'value': 100
            }
        }
    ))

    layout = get_boltshift_layout_template(dark_mode=dark_mode)
    layout['height'] = 220
    layout['margin'] = dict(l=15, r=15, t=35, b=15)
    fig.update_layout(layout)
    return fig

def plot_achievement_percentage(p2_data, category_name="Furniture", dark_mode=False):
    if p2_data is None or p2_data.empty:
        return create_empty_fig(f"{category_name} Target Achievement Rate", dark_mode=dark_mode)

    text_color = "#FFFFFF" if dark_mode else "#0F172A"
    colors = [BOLT_GREEN if val >= 100 else (BOLT_GOLD if val >= 60 else BOLT_RED) for val in p2_data['Achievement_Pct']]

    fig = go.Figure(go.Bar(
        x=p2_data['Month_Str'],
        y=p2_data['Achievement_Pct'],
        marker=dict(color=colors, cornerradius=6),
        text=[f"{val:.1f}%" for val in p2_data['Achievement_Pct']],
        textposition="outside",
        textfont=dict(size=10, color=text_color)
    ))

    fig.add_shape(
        type="line",
        x0=-0.5, x1=len(p2_data)-0.5,
        y0=100, y1=100,
        line=dict(color=BOLT_PURPLE, width=2, dash="dot")
    )

    layout = get_boltshift_layout_template(dark_mode=dark_mode)
    layout['title'] = dict(text=f"<b>{category_name} Target Achievement Rate (%)</b>", font=dict(size=14, color=text_color))
    layout['yaxis']['title'] = "Achievement %"
    
    fig.update_layout(layout)
    return fig

def plot_top_states_performance(state_metrics_df, dark_mode=False):
    if state_metrics_df is None or state_metrics_df.empty:
        return create_empty_fig("Top States Sales vs Profit", dark_mode=dark_mode)

    text_color = "#FFFFFF" if dark_mode else "#0F172A"
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=state_metrics_df['State'],
        y=state_metrics_df['Total_Sales'],
        name="Total Sales (₹)",
        marker=dict(color=BOLT_PURPLE, cornerradius=8),
        text=[f"₹{val:,.0f}" for val in state_metrics_df['Total_Sales']],
        textposition="outside",
        textfont=dict(size=10, color=text_color)
    ))

    fig.add_trace(go.Bar(
        x=state_metrics_df['State'],
        y=state_metrics_df['Total_Profit'],
        name="Total Profit (₹)",
        marker=dict(color=[BOLT_GREEN if p>=0 else BOLT_RED for p in state_metrics_df['Total_Profit']], cornerradius=8),
        text=[f"₹{val:,.0f}" for val in state_metrics_df['Total_Profit']],
        textposition="outside",
        textfont=dict(size=10, color=text_color)
    ))

    layout = get_boltshift_layout_template(dark_mode=dark_mode)
    layout['title'] = dict(text="<b>Top 5 States Total Sales vs Net Profit</b>", font=dict(size=14, color=text_color))
    layout['barmode'] = 'group'
    layout['yaxis']['title'] = "Amount (₹)"
    
    fig.update_layout(layout)
    return fig

def plot_city_scatter(city_metrics, dark_mode=False):
    if city_metrics is None or city_metrics.empty:
        return create_empty_fig("City Level Unit Economics", dark_mode=dark_mode)

    fig = px.scatter(
        city_metrics,
        x="Total_Sales",
        y="Avg_Profit_Per_Order",
        size="Order_Count",
        color="State",
        hover_name="City",
        hover_data=["Total_Profit", "Order_Count"],
        text="City",
        title="<b>City Level Unit Economics (Sales vs Avg Profit per Order)</b>",
        color_discrete_sequence=[BOLT_PURPLE, BOLT_GOLD, BOLT_PURPLE_DARK, BOLT_BLUE, BOLT_GREEN]
    )

    layout = get_boltshift_layout_template(dark_mode=dark_mode)
    fig.update_layout(layout)
    fig.update_traces(textposition='top center', marker=dict(opacity=0.85))
    return fig
