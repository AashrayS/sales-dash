import pandas as pd
import numpy as np
import os

def load_file(file_obj_or_path, sheet_name=0):
    """
    Reads an uploaded file (BytesIO/UploadedFile or file path) as Excel or CSV.
    Returns a pandas DataFrame.
    """
    if isinstance(file_obj_or_path, str):
        if file_obj_or_path.endswith('.csv'):
            return pd.read_csv(file_obj_or_path)
        else:
            return pd.read_excel(file_obj_or_path, sheet_name=sheet_name)
    else:
        filename = getattr(file_obj_or_path, 'name', '').lower()
        if filename.endswith('.csv'):
            return pd.read_csv(file_obj_or_path)
        else:
            return pd.read_excel(file_obj_or_path, sheet_name=sheet_name)

def clean_orders_df(df):
    """
    Cleans and standardizes List of Orders DataFrame.
    """
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    
    col_map = {
        'Order ID': 'Order ID',
        'OrderID': 'Order ID',
        'Order Date': 'Order Date',
        'OrderDate': 'Order Date',
        'CustomerName': 'Customer Name',
        'Customer Name': 'Customer Name',
        'State': 'State',
        'City': 'City'
    }
    df = df.rename(columns=col_map)
    
    for col in ['Order ID', 'Customer Name', 'State', 'City']:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
            
    if 'Order Date' in df.columns:
        df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
        
    return df

def clean_details_df(df):
    """
    Cleans and standardizes Order Details DataFrame.
    """
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    
    col_map = {
        'Order ID': 'Order ID',
        'OrderID': 'Order ID',
        'Amount': 'Amount',
        'Sales': 'Amount',
        'Profit': 'Profit',
        'Quantity': 'Quantity',
        'Qty': 'Quantity',
        'Category': 'Category',
        'Sub-Category': 'Sub-Category',
        'SubCategory': 'Sub-Category'
    }
    df = df.rename(columns=col_map)
    
    for num_col in ['Amount', 'Profit', 'Quantity']:
        if num_col in df.columns:
            df[num_col] = pd.to_numeric(df[num_col], errors='coerce').fillna(0)
            
    for str_col in ['Order ID', 'Category', 'Sub-Category']:
        if str_col in df.columns:
            df[str_col] = df[str_col].astype(str).str.strip()
            
    return df

def parse_target_period(val):
    """
    Parses Month of Order Date in Sales Target to a Period (YYYY-MM).
    Handles string dates (e.g. 'Apr-18'), datetimes, and Excel day-offset quirks.
    """
    if pd.isna(val):
        return pd.NaT
    if isinstance(val, pd.Period):
        return val
    if isinstance(val, (pd.Timestamp, np.datetime64)) or hasattr(val, 'year'):
        dt = pd.to_datetime(val)
        if dt.year == 2026: # Excel auto-converted Apr-18 as 18th Apr 2026
            yr = 2000 + dt.day
            mo = dt.month
            return pd.Period(year=yr, month=mo, freq='M')
        else:
            return pd.Period(dt, freq='M')
    
    val_str = str(val).strip()
    try:
        dt = pd.to_datetime(val_str, format='%b-%y')
        return pd.Period(dt, freq='M')
    except:
        try:
            dt = pd.to_datetime(val_str)
            if dt.year == 2026:
                yr = 2000 + dt.day
                mo = dt.month
                return pd.Period(year=yr, month=mo, freq='M')
            return pd.Period(dt, freq='M')
        except:
            return pd.NaT

def clean_target_df(df):
    """
    Cleans and standardizes Sales Target DataFrame.
    """
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    
    col_map = {
        'Month of Order Date': 'Month of Order Date',
        'Month': 'Month of Order Date',
        'Category': 'Category',
        'Target': 'Target',
        'Target Sales': 'Target'
    }
    df = df.rename(columns=col_map)
    
    if 'Target' in df.columns:
        df['Target'] = pd.to_numeric(df['Target'], errors='coerce').fillna(0)
    if 'Category' in df.columns:
        df['Category'] = df['Category'].astype(str).str.strip()
        
    if 'Month of Order Date' in df.columns:
        df['Period'] = df['Month of Order Date'].apply(parse_target_period)
        df['Month_Str'] = df['Period'].apply(lambda p: p.strftime('%b-%Y') if pd.notna(p) else '')
        
    return df

def merge_orders_and_details(orders_df, details_df):
    """
    Merges List of Orders and Order Details DataFrames on Order ID.
    Returns merged DataFrame with computed helper fields.
    """
    merged = pd.merge(orders_df, details_df, on='Order ID', how='inner')
    if 'Order Date' in merged.columns:
        merged['Period'] = merged['Order Date'].dt.to_period('M')
        merged['Year_Month'] = merged['Order Date'].dt.strftime('%Y-%m')
        merged['Month_Str'] = merged['Order Date'].dt.strftime('%b-%Y')
    return merged

def get_default_datasets(data_dir=None):
    """
    Loads default workspace datasets if they exist across any OS or server environment.
    """
    candidate_dirs = []
    if data_dir:
        candidate_dirs.append(data_dir)
        
    candidate_dirs.append(os.getcwd())
    candidate_dirs.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    candidate_dirs.append(os.path.dirname(os.path.abspath(__file__)))
    
    for c_dir in candidate_dirs:
        orders_path = os.path.join(c_dir, "List_of_Orders.xlsx")
        details_path = os.path.join(c_dir, "Order_Details.xlsx")
        target_path = os.path.join(c_dir, "Sales_target.xlsx")
        
        if os.path.exists(orders_path) and os.path.exists(details_path) and os.path.exists(target_path):
            orders_df = clean_orders_df(load_file(orders_path))
            details_df = clean_details_df(load_file(details_path))
            target_df = clean_target_df(load_file(target_path))
            merged_df = merge_orders_and_details(orders_df, details_df)
            return orders_df, details_df, target_df, merged_df
            
    return None, None, None, None
