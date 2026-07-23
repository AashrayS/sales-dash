import pandas as pd
import numpy as np

def run_part1_analysis(merged_df):
    """
    Part 1: Sales and Profitability Analysis.
    Handles empty or partially filtered DataFrames defensively.
    """
    if merged_df.empty:
        empty_cat = pd.DataFrame(columns=['Category', 'Total_Sales', 'Total_Profit', 'Total_Quantity', 'Unique_Orders', 'Line_Items', 'Avg_Profit_Per_Order', 'Profit_Margin_Pct'])
        empty_sub = pd.DataFrame(columns=['Category', 'Sub-Category', 'Total_Sales', 'Total_Profit', 'Total_Quantity', 'Line_Items', 'Profit_Margin_Pct', 'Avg_Profit_Per_Item'])
        empty_ins = pd.DataFrame(columns=['Category', 'Status', 'Sales', 'Profit', 'Margin_%', 'Avg_Profit_Order', 'Key_Driver', 'Top_SubCategory', 'Worst_SubCategory'])
        return {'category_summary': empty_cat, 'subcategory_summary': empty_sub, 'insights': empty_ins}

    # Group by Category
    cat_summary = merged_df.groupby('Category').agg(
        Total_Sales=('Amount', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Quantity=('Quantity', 'sum'),
        Unique_Orders=('Order ID', 'nunique'),
        Line_Items=('Order ID', 'count')
    ).reset_index()

    cat_summary['Avg_Profit_Per_Order'] = np.where(
        cat_summary['Unique_Orders'] > 0,
        cat_summary['Total_Profit'] / cat_summary['Unique_Orders'],
        0
    )
    cat_summary['Profit_Margin_Pct'] = np.where(
        cat_summary['Total_Sales'] > 0,
        (cat_summary['Total_Profit'] / cat_summary['Total_Sales']) * 100,
        0
    )

    # Sort by Total Sales descending
    cat_summary = cat_summary.sort_values(by='Total_Sales', ascending=False).reset_index(drop=True)

    # Sub-Category Level Breakdown
    sub_summary = merged_df.groupby(['Category', 'Sub-Category']).agg(
        Total_Sales=('Amount', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Quantity=('Quantity', 'sum'),
        Line_Items=('Order ID', 'count')
    ).reset_index()

    sub_summary['Profit_Margin_Pct'] = np.where(
        sub_summary['Total_Sales'] > 0,
        (sub_summary['Total_Profit'] / sub_summary['Total_Sales']) * 100,
        0
    )
    sub_summary['Avg_Profit_Per_Item'] = np.where(
        sub_summary['Line_Items'] > 0,
        sub_summary['Total_Profit'] / sub_summary['Line_Items'],
        0
    )
    sub_summary = sub_summary.sort_values(by=['Category', 'Total_Sales'], ascending=[True, False]).reset_index(drop=True)

    # Identify Top Performers and Underperformers
    performance_insights = []
    for _, row in cat_summary.iterrows():
        cat = row['Category']
        sales = row['Total_Sales']
        profit = row['Total_Profit']
        margin = row['Profit_Margin_Pct']
        avg_profit = row['Avg_Profit_Per_Order']
        
        # Sub-category drivers
        cat_subs = sub_summary[sub_summary['Category'] == cat]
        top_sub_name = "N/A"
        top_sub_margin = 0.0
        worst_sub_name = "N/A"
        worst_sub_margin = 0.0
        
        if not cat_subs.empty:
            top_sub_row = cat_subs.sort_values(by='Profit_Margin_Pct', ascending=False).iloc[0]
            worst_sub_row = cat_subs.sort_values(by='Profit_Margin_Pct', ascending=True).iloc[0]
            top_sub_name = top_sub_row['Sub-Category']
            top_sub_margin = top_sub_row['Profit_Margin_Pct']
            worst_sub_name = worst_sub_row['Sub-Category']
            worst_sub_margin = worst_sub_row['Profit_Margin_Pct']
        
        if margin >= 7.0:
            status = "Top Performer"
            reason = (f"High revenue contribution (₹{sales:,.0f}) and strong profit margin ({margin:.2f}%). "
                      f"Driven by high-margin items like '{top_sub_name}' ({top_sub_margin:.1f}% margin). "
                      f"However, profit is slightly diluted by volume drivers like '{worst_sub_name}' ({worst_sub_margin:.1f}% margin).")
        elif margin >= 4.0:
            status = "Moderate Performer"
            reason = (f"Highest revenue contribution (₹{sales:,.0f}) and solid average profit per order (₹{avg_profit:.2f}), "
                      f"but overall profit margin ({margin:.2f}%) is constrained by low margins in '{worst_sub_name}' ({worst_sub_margin:.1f}% margin).")
        else:
            status = "Underperformer"
            reason = (f"Low profit margin ({margin:.2f}%) and average profit per order of ₹{avg_profit:.2f}. "
                      f"Severe margin compression caused by low/negative margin items like '{worst_sub_name}' ({worst_sub_margin:.1f}% margin).")
            
        performance_insights.append({
            'Category': cat,
            'Status': status,
            'Sales': sales,
            'Profit': profit,
            'Margin_%': margin,
            'Avg_Profit_Order': avg_profit,
            'Key_Driver': reason,
            'Top_SubCategory': top_sub_name,
            'Worst_SubCategory': worst_sub_name
        })

    return {
        'category_summary': cat_summary,
        'subcategory_summary': sub_summary,
        'insights': pd.DataFrame(performance_insights)
    }

def run_part2_analysis(target_df, merged_df, category_filter='Furniture'):
    """
    Part 2: Target Achievement Analysis.
    Safely computes MoM target changes and actual achievement even when filtered.
    """
    df_tgt = target_df.copy()
    if 'Period' not in df_tgt.columns and 'Month of Order Date' in df_tgt.columns:
        from src.data_loader import parse_target_period
        df_tgt['Period'] = df_tgt['Month of Order Date'].apply(parse_target_period)
        
    df_tgt['Month_Str'] = df_tgt['Period'].apply(lambda p: p.strftime('%b-%Y') if pd.notna(p) else '')
    df_tgt = df_tgt.sort_values(by=['Category', 'Period'])

    # Filter target for selected category
    cat_tgt = df_tgt[df_tgt['Category'].astype(str).str.lower() == str(category_filter).lower()].copy()
    
    if cat_tgt.empty:
        # Fallback if selected category is not in target_df
        cat_tgt = pd.DataFrame(columns=['Category', 'Period', 'Month_Str', 'Target'])
    
    cat_tgt['MoM_Target_Change_Pct'] = cat_tgt['Target'].pct_change() * 100
    cat_tgt['MoM_Target_Change_Pct'] = cat_tgt['MoM_Target_Change_Pct'].fillna(0)

    # Actual Sales per category per month from merged_df
    merged_copy = merged_df.copy()
    if not merged_copy.empty:
        if 'Period' not in merged_copy.columns and 'Order Date' in merged_copy.columns:
            merged_copy['Period'] = merged_copy['Order Date'].dt.to_period('M')

        cat_merged = merged_copy[merged_copy['Category'].astype(str).str.lower() == str(category_filter).lower()]
        actual_mo = cat_merged.groupby('Period')['Amount'].sum().reset_index()
        actual_mo.rename(columns={'Amount': 'Actual_Sales'}, inplace=True)
    else:
        actual_mo = pd.DataFrame(columns=['Period', 'Actual_Sales'])

    # Merge target with actuals
    if not cat_tgt.empty:
        combined = pd.merge(cat_tgt, actual_mo, on='Period', how='left').fillna({'Actual_Sales': 0})
    else:
        combined = actual_mo.copy()
        combined['Category'] = category_filter
        combined['Target'] = 0
        combined['Month_Str'] = combined['Period'].apply(lambda p: p.strftime('%b-%Y') if pd.notna(p) else '')
        combined['MoM_Target_Change_Pct'] = 0

    combined['Achievement_Pct'] = np.where(
        combined['Target'] > 0,
        (combined['Actual_Sales'] / combined['Target']) * 100,
        0
    )
    combined['Variance'] = combined['Actual_Sales'] - combined['Target']
    if not combined.empty and 'Actual_Sales' in combined.columns and combined['Actual_Sales'].abs().sum() > 0:
        combined['MoM_Actual_Change_Pct'] = combined['Actual_Sales'].astype(float).pct_change().fillna(0.0) * 100
        combined['MoM_Actual_Change_Pct'] = combined['MoM_Actual_Change_Pct'].replace([np.inf, -np.inf], 0.0)
    else:
        combined['MoM_Actual_Change_Pct'] = 0.0

    # Fluctuation & Seasonality Analysis
    fluctuations = []
    for idx, row in combined.iterrows():
        ach = row['Achievement_Pct']
        m_str = row['Month_Str']
        act = row['Actual_Sales']
        tgt = row['Target']
        mom_tgt = row['MoM_Target_Change_Pct']
        
        if ach >= 100:
            status = "Target Exceeded (Spike)"
            notes = f"Outstanding performance (₹{act:,.0f} vs target ₹{tgt:,.0f}). Seasonality peak / surge."
        elif ach >= 60:
            status = "Moderate Gap"
            notes = f"Achieved {ach:.1f}% of target. Regular demand period."
        else:
            status = "Severe Shortfall (Drop)"
            notes = f"Achieved {ach:.1f}% of target (₹{act:,.0f} vs target ₹{tgt:,.0f}). Shortfall period."
            
        fluctuations.append({
            'Month': m_str,
            'Target': tgt,
            'Actual_Sales': act,
            'Achievement_%': ach,
            'MoM_Target_Change_%': mom_tgt,
            'Status': status,
            'Notes': notes
        })

    # Summary metrics - Defensive check for argmax / empty
    avg_target_growth = combined['MoM_Target_Change_Pct'].mean() if not combined.empty else 0.0
    total_target = combined['Target'].sum() if not combined.empty else 0.0
    total_actual = combined['Actual_Sales'].sum() if not combined.empty else 0.0
    overall_achievement = (total_actual / total_target * 100) if total_target > 0 else 0.0

    best_month = "N/A"
    worst_month = "N/A"

    if not combined.empty and 'Achievement_Pct' in combined.columns and len(combined) > 0:
        try:
            best_idx = combined['Achievement_Pct'].idxmax()
            worst_idx = combined['Achievement_Pct'].idxmin()
            if pd.notna(best_idx):
                best_month = combined.loc[best_idx]['Month_Str']
            if pd.notna(worst_idx):
                worst_month = combined.loc[worst_idx]['Month_Str']
        except:
            pass

    return {
        'category': category_filter,
        'data': combined,
        'fluctuations': pd.DataFrame(fluctuations),
        'summary': {
            'Total_Target': total_target,
            'Total_Actual': total_actual,
            'Overall_Achievement_Pct': overall_achievement,
            'Avg_MoM_Target_Growth_Pct': avg_target_growth,
            'Best_Month': best_month,
            'Worst_Month': worst_month
        }
    }

def run_part3_analysis(orders_df, merged_df, top_n=5):
    """
    Part 3: Regional Performance Insights.
    Safely calculates top state metrics aligned with the filtered merged_df dataset.
    """
    if merged_df.empty:
        empty_states = pd.DataFrame(columns=['State', 'Order_Count', 'Total_Sales', 'Total_Profit', 'Avg_Profit_Per_Order', 'Profit_Margin_Pct'])
        empty_cities = pd.DataFrame(columns=['State', 'City', 'Order_Count', 'Total_Sales', 'Total_Profit', 'Avg_Profit_Per_Order', 'Profit_Margin_Pct'])
        empty_disp = pd.DataFrame(columns=['State', 'Priority_Status', 'Sales', 'Profit', 'Avg_Profit_Per_Order', 'Margin_%', 'Best_City', 'Underperforming_City', 'Actionable_Recommendation'])
        return {'top_states': empty_states, 'city_metrics': empty_cities, 'regional_disparities': empty_disp}

    # Order count by state directly from merged_df (to respect category filtering!)
    state_order_counts = merged_df.groupby('State')['Order ID'].nunique().reset_index(name='Order_Count')
    top_states_df = state_order_counts.sort_values(by='Order_Count', ascending=False).head(top_n).reset_index(drop=True)
    top_state_list = top_states_df['State'].tolist()

    top_merged = merged_df[merged_df['State'].isin(top_state_list)].copy()

    # Calculate metrics for each top state
    state_metrics = []
    for state in top_state_list:
        st_data = top_merged[top_merged['State'] == state]
        order_cnt = st_data['Order ID'].nunique()
        tot_sales = st_data['Amount'].sum()
        tot_profit = st_data['Profit'].sum()
        avg_profit = tot_profit / order_cnt if order_cnt > 0 else 0
        profit_margin = (tot_profit / tot_sales * 100) if tot_sales > 0 else 0
        
        state_metrics.append({
            'State': state,
            'Order_Count': order_cnt,
            'Total_Sales': tot_sales,
            'Total_Profit': tot_profit,
            'Avg_Profit_Per_Order': avg_profit,
            'Profit_Margin_Pct': profit_margin
        })

    state_metrics_df = pd.DataFrame(state_metrics)

    # City-level analysis within top states
    city_metrics = top_merged.groupby(['State', 'City']).agg(
        Order_Count=('Order ID', 'nunique'),
        Total_Sales=('Amount', 'sum'),
        Total_Profit=('Profit', 'sum')
    ).reset_index()
    
    city_metrics['Avg_Profit_Per_Order'] = np.where(
        city_metrics['Order_Count'] > 0,
        city_metrics['Total_Profit'] / city_metrics['Order_Count'],
        0
    )
    city_metrics['Profit_Margin_Pct'] = np.where(
        city_metrics['Total_Sales'] > 0,
        (city_metrics['Total_Profit'] / city_metrics['Total_Sales']) * 100,
        0
    )
    city_metrics = city_metrics.sort_values(by=['State', 'Total_Sales'], ascending=[True, False]).reset_index(drop=True)

    # Identify Regional Disparities & Strategic Priorities
    disparities = []
    for _, row in state_metrics_df.iterrows():
        st = row['State']
        sales = row['Total_Sales']
        profit = row['Total_Profit']
        avg_prof = row['Avg_Profit_Per_Order']
        margin = row['Profit_Margin_Pct']
        st_cities = city_metrics[city_metrics['State'] == st]
        
        best_city_str = "N/A"
        worst_city_str = "N/A"
        
        if not st_cities.empty:
            best_city_row = st_cities.sort_values(by='Avg_Profit_Per_Order', ascending=False).iloc[0]
            worst_city_row = st_cities.sort_values(by='Avg_Profit_Per_Order', ascending=True).iloc[0]
            best_city_str = f"{best_city_row['City']} (₹{best_city_row['Avg_Profit_Per_Order']:.1f}/order)"
            worst_city_str = f"{worst_city_row['City']} (₹{worst_city_row['Avg_Profit_Per_Order']:.1f}/order)"
        
        if profit < 0:
            priority = "High Priority (Turnaround Required)"
            rec = f"Net Loss state (-₹{abs(profit):,.0f}). Loss driven heavily by low unit-economic cities ({worst_city_str}). Restructure delivery & discount policy."
        elif margin < 3.0:
            priority = "Medium Priority (Margin Optimization)"
            rec = f"Low profit margin ({margin:.2f}%) despite order volume. Optimize courier and basket sizes in underperforming areas."
        else:
            priority = "Growth Expansion Priority"
            rec = f"Strong profit margin ({margin:.2f}%) and average profit of ₹{avg_prof:.2f}/order. Key engine is {best_city_str}. Expand hyper-local marketing."
            
        disparities.append({
            'State': st,
            'Priority_Status': priority,
            'Sales': sales,
            'Profit': profit,
            'Avg_Profit_Per_Order': avg_prof,
            'Margin_%': margin,
            'Best_City': best_city_str,
            'Underperforming_City': worst_city_str,
            'Actionable_Recommendation': rec
        })

    return {
        'top_states': state_metrics_df,
        'city_metrics': city_metrics,
        'regional_disparities': pd.DataFrame(disparities)
    }
