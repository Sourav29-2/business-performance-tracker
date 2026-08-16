import pandas as pd
from typing import Dict, Any, List

def load_csv(filepath: str) -> pd.DataFrame:
    """
    Loads data from a CSV file.
    
    Args:
        filepath (str): The path to the CSV file.
        
    Returns:
        pd.DataFrame: The loaded dataset.
    """
    try:
        df = pd.read_csv(filepath)
        print(f"Successfully loaded {filepath}")
        print(f"Shape: {df.shape}")
        print("Data Types:")
        print(df.dtypes)
        return df
    except Exception as e:
        print(f"Error loading CSV {filepath}: {e}")
        return pd.DataFrame()

def load_excel(filepath: str) -> pd.DataFrame:
    """
    Loads data from an Excel file.
    
    Args:
        filepath (str): The path to the Excel file.
        
    Returns:
        pd.DataFrame: The loaded dataset.
    """
    try:
        df = pd.read_excel(filepath)
        print(f"Successfully loaded {filepath}")
        return df
    except Exception as e:
        print(f"Error loading Excel {filepath}: {e}")
        return pd.DataFrame()

def validate_data(df: pd.DataFrame, required_columns: List[str]) -> bool:
    """
    Validates that the dataframe contains the required columns.
    
    Args:
        df (pd.DataFrame): The dataframe to validate.
        required_columns (list): List of required column names.
        
    Returns:
        bool: True if all required columns are present, False otherwise.
    """
    missing_cols = [col for col in required_columns if col not in df.columns]
    if missing_cols:
        print(f"Validation failed. Missing columns: {missing_cols}")
        return False
    return True

def get_data_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Returns a summary of the dataset including shape, types, and null counts.
    
    Args:
        df (pd.DataFrame): The dataframe to summarize.
        
    Returns:
        dict: A dictionary containing the summary statistics.
    """
    summary = {
        'shape': df.shape,
        'dtypes': df.dtypes.to_dict(),
        'null_counts': df.isnull().sum().to_dict(),
        'memory_usage_mb': df.memory_usage(deep=True).sum() / (1024 * 1024)
    }
    return summary
