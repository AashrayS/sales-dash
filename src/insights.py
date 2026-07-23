import pandas as pd

def safe_get_value(df, col_name, row_idx=0, default="N/A"):
    if df is not None and not df.empty and col_name in df.columns:
        if len(df) > row_idx:
            val = df.iloc[row_idx][col_name]
            return val if pd.notna(val) else default
    return default

def generate_jar_executive_insights(part1_res, part2_res, part3_res):
    """
    Generates strategic growth insights and actionable business recommendations tailored for Jar.
    Safely adapts to any category or state filter selections.
    """
    cat_df = part1_res['category_summary']
    sub_df = part1_res['subcategory_summary']
    part2_sum = part2_res['summary']
    p2_data = part2_res['data']
    top_states = part3_res['top_states']
    cities = part3_res['city_metrics']

    # Defensive check if empty
    if cat_df.empty:
        return {
            'part1': [{'title': 'No Category Data Selected', 'severity': 'INFO', 'detail': 'Please adjust your sidebar filters to view category insights.'}],
            'part2': [{'title': 'No Target Data Selected', 'severity': 'INFO', 'detail': 'Please adjust your sidebar filters to view target insights.'}],
            'part3': [{'title': 'No Regional Data Selected', 'severity': 'INFO', 'detail': 'Please adjust your sidebar filters to view regional insights.'}]
        }

    # Total Overall Metrics
    total_revenue = cat_df['Total_Sales'].sum() if 'Total_Sales' in cat_df.columns else 0
    total_profit = cat_df['Total_Profit'].sum() if 'Total_Profit' in cat_df.columns else 0
    overall_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0

    # Part 1 Insights
    top_cat_name = safe_get_value(cat_df, 'Category', 0, "N/A")
    worst_cat_df = cat_df.sort_values(by='Profit_Margin_Pct') if not cat_df.empty else cat_df
    worst_cat_name = safe_get_value(worst_cat_df, 'Category', 0, "N/A")
    worst_cat_margin = safe_get_value(worst_cat_df, 'Profit_Margin_Pct', 0, 0.0)

    # Sub-category checks
    saree_row = sub_df[sub_df['Sub-Category'].astype(str).str.lower() == 'saree'] if not sub_df.empty else pd.DataFrame()
    saree_sales = saree_row['Total_Sales'].values[0] if len(saree_row) > 0 else 0
    saree_profit = saree_row['Total_Profit'].values[0] if len(saree_row) > 0 else 0

    table_row = sub_df[sub_df['Sub-Category'].astype(str).str.lower() == 'tables'] if not sub_df.empty else pd.DataFrame()
    table_loss = table_row['Total_Profit'].values[0] if len(table_row) > 0 else 0

    game_row = sub_df[sub_df['Sub-Category'].astype(str).str.lower() == 'electronic games'] if not sub_df.empty else pd.DataFrame()
    game_loss = game_row['Total_Profit'].values[0] if len(game_row) > 0 else 0

    part1_insights = [
        {
            'title': 'Category Margin Divergence',
            'severity': 'HIGH',
            'detail': f"Filtered revenue stands at **₹{total_revenue:,.0f}** generating **₹{total_profit:,.0f}** net profit (**{overall_margin:.2f}% profit margin**). "
                      f"Top revenue category in current selection is **{top_cat_name}**. "
                      f"Lowest margin category in current selection is **{worst_cat_name}** ({worst_cat_margin:.2f}% margin)."
        }
    ]

    # Add leakage note if applicable items exist in filter
    leakage_notes = []
    if saree_sales > 0:
        s_margin = (saree_profit / saree_sales * 100) if saree_sales > 0 else 0
        leakage_notes.append(f"• **Sarees**: Generated ₹{saree_sales:,.0f} sales with ₹{saree_profit:,.0f} profit ({s_margin:.2f}% margin).")
    if table_loss != 0:
        leakage_notes.append(f"• **Furniture Tables**: Net Profit of ₹{table_loss:,.0f} due to freight/shipping costs.")
    if game_loss != 0:
        leakage_notes.append(f"• **Electronic Games**: Net Profit of ₹{game_loss:,.0f}.")

    if leakage_notes:
        part1_insights.append({
            'title': 'Profit Leakage & Margin Drivers',
            'severity': 'CRITICAL',
            'detail': "\n".join(leakage_notes)
        })

    part1_insights.append({
        'title': 'Portfolio Action Plan',
        'severity': 'RECOMMENDATION',
        'detail': "• **Bundle High-Margin Items**: Pair low-margin volume drivers with high-margin items (e.g., T-shirts, Accessories, Bookcases).\n"
                  "• **Revise Heavy Goods Shipping**: Introduce a minimum order threshold or flat logistics charge for bulky goods.\n"
                  "• **Renegotiate Vendor Terms**: Restructure procurement margins for low-performing items."
    })

    # Part 2 Insights
    p2_cat = part2_res.get('category', 'Selected Category')
    best_m = part2_sum.get('Best_Month', 'N/A')
    worst_m = part2_sum.get('Worst_Month', 'N/A')
    ach_pct = part2_sum.get('Overall_Achievement_Pct', 0.0)

    part2_insights = [
        {
            'title': f'{p2_cat} Target Volatility & Seasonality Mismatch',
            'severity': 'HIGH',
            'detail': f"{p2_cat} overall target achievement rate is **{ach_pct:.1f}%**. "
                      f"Peak achievement occurs in **{best_m}**, while lowest achievement is observed in **{worst_m}**."
        },
        {
            'title': 'Target Alignment & Forecasting Strategy',
            'severity': 'RECOMMENDATION',
            'detail': "• **Seasonality-Weighted Target Model**: Transition from linear target growth to a quarterly seasonality-weighted target model.\n"
                      "• **Agile Target Recalibration**: Establish a rolling 90-day review loop to adjust category targets based on trailing 3-month actual velocity.\n"
                      "• **Target-Linked Growth Campaigns**: Align Jar growth campaigns (e.g. daily gold cashback rewards) with off-peak drop months to smooth out demand curves."
        }
    ]

    # Part 3 Insights
    state_notes = []
    if not top_states.empty:
        for _, st_row in top_states.head(4).iterrows():
            st_name = st_row['State']
            st_sales = st_row['Total_Sales']
            st_prof = st_row['Total_Profit']
            st_margin = st_row['Profit_Margin_Pct']
            state_notes.append(f"• **{st_name}**: {st_row['Order_Count']} orders, ₹{st_sales:,.0f} sales, ₹{st_prof:,.0f} profit ({st_margin:.2f}% margin).")

    part3_insights = [
        {
            'title': 'Regional Volume vs. Profitability Disparities',
            'severity': 'HIGH',
            'detail': "\n".join(state_notes) if state_notes else "No regional data selected."
        },
        {
            'title': 'Regional Growth & Turnaround Directives',
            'severity': 'RECOMMENDATION',
            'detail': "1) **Tier-1/2 Expansion Focus**: Scale acquisition campaigns in cities showing superior unit economics (e.g., Pune, Indore, Surat).\n"
                      "2) **Regional Logistics Optimization**: Audit fulfillment nodes in low-profit cities to reduce return rates and courier overhead.\n"
                      "3) **Jar Financial Platform Synergy**: Integrate Jar's core UPI daily savings and gold rewards in high-volume Tier-2 cities to drive user retention."
        }
    ]

    return {
        'part1': part1_insights,
        'part2': part2_insights,
        'part3': part3_insights
    }
