import pandas as pd
import numpy as np
import os
from typing import List

def handle_missing_values(df: pd.DataFrame, strategy: str = 'median') -> pd.DataFrame:
    """
    Handles missing values in the dataframe. Numeric columns are filled with median by default,
    and categorical columns are filled with mode.
    
    Args:
        df (pd.DataFrame): The dataframe to clean.
        strategy (str): The strategy to use for numeric columns ('median' or 'mean').
        
    Returns:
        pd.DataFrame: Dataframe with missing values handled.
    """
    df_clean = df.copy()
    
    for col in df_clean.columns:
        if df_clean[col].dtype in ['int64', 'float64']:
            if strategy == 'median':
                fill_val = df_clean[col].median()
            else:
                fill_val = df_clean[col].mean()
            df_clean[col].fillna(fill_val, inplace=True)
        else:
            mode_vals = df_clean[col].mode()
            if not mode_vals.empty:
                df_clean[col].fillna(mode_vals[0], inplace=True)
                
    return df_clean

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Removes duplicate rows from the dataframe.
    
    Args:
        df (pd.DataFrame): The dataframe to clean.
        
    Returns:
        pd.DataFrame: Dataframe without duplicates.
    """
    return df.drop_duplicates()

def fix_data_types(df: pd.DataFrame, date_columns: List[str], numeric_columns: List[str]) -> pd.DataFrame:
    """
    Fixes data types for date and numeric columns.
    
    Args:
        df (pd.DataFrame): The dataframe to clean.
        date_columns (list): List of columns to convert to datetime.
        numeric_columns (list): List of columns to convert to numeric.
        
    Returns:
        pd.DataFrame: Dataframe with corrected data types.
    """
    df_clean = df.copy()
    
    for col in date_columns:
        if col in df_clean.columns:
            df_clean[col] = pd.to_datetime(df_clean[col], errors='coerce')
            
    for col in numeric_columns:
        if col in df_clean.columns:
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
            
    return df_clean

def remove_outliers(df: pd.DataFrame, column: str, method: str = 'iqr') -> pd.DataFrame:
    """
    Removes outliers from a specific column using the IQR method.
    
    Args:
        df (pd.DataFrame): The dataframe to clean.
        column (str): The column to check for outliers.
        method (str): The method to use ('iqr' is currently supported).
        
    Returns:
        pd.DataFrame: Dataframe without outliers in the specified column.
    """
    df_clean = df.copy()
    
    if method == 'iqr' and column in df_clean.columns and df_clean[column].dtype in ['int64', 'float64']:
        Q1 = df_clean[column].quantile(0.25)
        Q3 = df_clean[column].quantile(0.75)
        IQR = Q3 - Q1
        
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        df_clean = df_clean[(df_clean[column] >= lower_bound) & (df_clean[column] <= upper_bound)]
        
    return df_clean

def clean_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    """
    Runs all cleaning steps in sequence and saves the output.
    
    Args:
        df (pd.DataFrame): The raw dataframe.
        
    Returns:
        pd.DataFrame: The fully cleaned dataframe.
    """
    # 1. Remove duplicates
    df = remove_duplicates(df)
    
    # 2. Fix data types
    date_cols = ['date']
    numeric_cols = ['impressions', 'clicks', 'conversions', 'spend', 'revenue']
    df = fix_data_types(df, date_columns=date_cols, numeric_columns=numeric_cols)
    
    # 3. Handle missing values
    df = handle_missing_values(df, strategy='median')
    
    # 4. Remove outliers on spend and revenue
    df = remove_outliers(df, 'spend')
    df = remove_outliers(df, 'revenue')
    
    # Save cleaned data
    os.makedirs('data/cleaned', exist_ok=True)
    df.to_csv('data/cleaned/ad_campaigns_cleaned.csv', index=False)
    
    return df
