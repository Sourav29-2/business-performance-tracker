import pandas as pd
import numpy as np
from typing import Dict, Any

def calculate_ctr(df: pd.DataFrame) -> pd.Series:
    """Calculates Click-Through Rate (CTR) percentage."""
    return np.where(df['impressions'] > 0, (df['clicks'] / df['impressions']) * 100, 0.0)

def calculate_cpc(df: pd.DataFrame) -> pd.Series:
    """Calculates Cost Per Click (CPC)."""
    return np.where(df['clicks'] > 0, df['spend'] / df['clicks'], 0.0)

def calculate_cpa(df: pd.DataFrame) -> pd.Series:
    """Calculates Cost Per Acquisition/Conversion (CPA)."""
    return np.where(df['conversions'] > 0, df['spend'] / df['conversions'], 0.0)

def calculate_roas(df: pd.DataFrame) -> pd.Series:
    """Calculates Return on Ad Spend (ROAS)."""
    return np.where(df['spend'] > 0, df['revenue'] / df['spend'], 0.0)

def calculate_conversion_rate(df: pd.DataFrame) -> pd.Series:
    """Calculates Conversion Rate percentage."""
    return np.where(df['clicks'] > 0, (df['conversions'] / df['clicks']) * 100, 0.0)

def calculate_all_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds all KPI columns to the dataframe.
    
    Args:
        df (pd.DataFrame): The dataframe with base metrics.
        
    Returns:
        pd.DataFrame: Dataframe with calculated KPI columns.
    """
    df_kpi = df.copy()
    df_kpi['ctr'] = calculate_ctr(df_kpi)
    df_kpi['cpc'] = calculate_cpc(df_kpi)
    df_kpi['cpa'] = calculate_cpa(df_kpi)
    df_kpi['roas'] = calculate_roas(df_kpi)
    df_kpi['conversion_rate'] = calculate_conversion_rate(df_kpi)
    return df_kpi

def get_kpi_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Aggregates high-level KPIs for the entire dataset.
    
    Args:
        df (pd.DataFrame): Dataframe with metrics.
        
    Returns:
        dict: Aggregated KPIs.
    """
    total_spend = df['spend'].sum()
    total_revenue = df['revenue'].sum()
    total_clicks = df['clicks'].sum()
    total_impressions = df['impressions'].sum()
    total_conversions = df['conversions'].sum()
    
    avg_ctr = (total_clicks / total_impressions * 100) if total_impressions > 0 else 0
    overall_roas = (total_revenue / total_spend) if total_spend > 0 else 0
    overall_cpa = (total_spend / total_conversions) if total_conversions > 0 else 0
    
    return {
        'total_spend': total_spend,
        'total_revenue': total_revenue,
        'avg_ctr': avg_ctr,
        'overall_roas': overall_roas,
        'overall_cpa': overall_cpa
    }

def get_weekly_trends(df: pd.DataFrame, date_col: str = 'date') -> pd.DataFrame:
    """
    Resamples data to weekly and calculates KPIs.
    
    Args:
        df (pd.DataFrame): Dataframe with dates and metrics.
        date_col (str): Name of the date column.
        
    Returns:
        pd.DataFrame: Weekly aggregated dataframe with KPIs.
    """
    df_time = df.copy()
    if not pd.api.types.is_datetime64_any_dtype(df_time[date_col]):
        df_time[date_col] = pd.to_datetime(df_time[date_col])
        
    df_time.set_index(date_col, inplace=True)
    weekly_df = df_time.resample('W').agg({
        'impressions': 'sum',
        'clicks': 'sum',
        'conversions': 'sum',
        'spend': 'sum',
        'revenue': 'sum'
    }).reset_index()
    
    return calculate_all_kpis(weekly_df)

def get_monthly_trends(df: pd.DataFrame, date_col: str = 'date') -> pd.DataFrame:
    """
    Resamples data to monthly and calculates KPIs.
    
    Args:
        df (pd.DataFrame): Dataframe with dates and metrics.
        date_col (str): Name of the date column.
        
    Returns:
        pd.DataFrame: Monthly aggregated dataframe with KPIs.
    """
    df_time = df.copy()
    if not pd.api.types.is_datetime64_any_dtype(df_time[date_col]):
        df_time[date_col] = pd.to_datetime(df_time[date_col])
        
    df_time.set_index(date_col, inplace=True)
    monthly_df = df_time.resample('ME').agg({
        'impressions': 'sum',
        'clicks': 'sum',
        'conversions': 'sum',
        'spend': 'sum',
        'revenue': 'sum'
    }).reset_index()
    
    return calculate_all_kpis(monthly_df)
