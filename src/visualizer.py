import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set global style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_theme(style="whitegrid", palette="muted")

def plot_campaign_performance(df: pd.DataFrame, metric: str = 'revenue', save_path: str = None):
    """Plots a bar chart comparing campaigns by a specific metric."""
    plt.figure(figsize=(10, 6))
    grouped = df.groupby('campaign_name')[metric].sum().reset_index()
    grouped = grouped.sort_values(by=metric, ascending=False)
    
    sns.barplot(data=grouped, x='campaign_name', y=metric)
    plt.title(f'Campaign Performance by {metric.capitalize()}')
    plt.xlabel('Campaign Name')
    plt.ylabel(metric.capitalize())
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path)
    plt.close()

def plot_platform_comparison(df: pd.DataFrame, save_path: str = None):
    """Plots a grouped bar chart for platforms."""
    plt.figure(figsize=(10, 6))
    grouped = df.groupby('platform')[['spend', 'revenue']].sum().reset_index()
    melted = pd.melt(grouped, id_vars=['platform'], value_vars=['spend', 'revenue'], 
                     var_name='Metric', value_name='Amount')
    
    sns.barplot(data=melted, x='platform', y='Amount', hue='Metric')
    plt.title('Platform Comparison: Spend vs Revenue')
    plt.xlabel('Platform')
    plt.ylabel('Amount ($)')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path)
    plt.close()

def plot_trend_over_time(df: pd.DataFrame, metric: str = 'revenue', save_path: str = None):
    """Plots a line chart showing daily or weekly trend."""
    plt.figure(figsize=(12, 6))
    if not pd.api.types.is_datetime64_any_dtype(df['date']):
        df['date'] = pd.to_datetime(df['date'])
        
    daily = df.groupby('date')[metric].sum().reset_index()
    
    sns.lineplot(data=daily, x='date', y=metric)
    plt.title(f'Trend of {metric.capitalize()} Over Time')
    plt.xlabel('Date')
    plt.ylabel(metric.capitalize())
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path)
    plt.close()

def plot_spend_distribution(df: pd.DataFrame, save_path: str = None):
    """Plots a pie chart of spend distribution by platform."""
    plt.figure(figsize=(8, 8))
    spend_by_platform = df.groupby('platform')['spend'].sum()
    
    plt.pie(spend_by_platform, labels=spend_by_platform.index, autopct='%1.1f%%', startangle=90)
    plt.title('Spend Distribution by Platform')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path)
    plt.close()

def plot_correlation_heatmap(df: pd.DataFrame, save_path: str = None):
    """Plots a heatmap of numeric correlations."""
    plt.figure(figsize=(10, 8))
    numeric_df = df.select_dtypes(include=['int64', 'float64'])
    corr = numeric_df.corr()
    
    sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1, fmt=".2f")
    plt.title('Correlation Heatmap of Metrics')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path)
    plt.close()

def plot_kpi_dashboard(df: pd.DataFrame, save_path: str = None):
    """Plots a 2x2 subplot dashboard with key charts."""
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    # Plot 1: Campaign Revenue
    grouped_camp = df.groupby('campaign_name')['revenue'].sum().sort_values(ascending=False)
    sns.barplot(x=grouped_camp.index, y=grouped_camp.values, ax=axes[0, 0])
    axes[0, 0].set_title('Revenue by Campaign')
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Plot 2: Platform Spend vs Revenue
    grouped_plat = df.groupby('platform')[['spend', 'revenue']].sum().reset_index()
    melted = pd.melt(grouped_plat, id_vars=['platform'], value_vars=['spend', 'revenue'])
    sns.barplot(data=melted, x='platform', y='value', hue='variable', ax=axes[0, 1])
    axes[0, 1].set_title('Spend vs Revenue by Platform')
    
    # Plot 3: Trend Over Time
    if not pd.api.types.is_datetime64_any_dtype(df['date']):
        df['date'] = pd.to_datetime(df['date'])
    daily_rev = df.groupby('date')['revenue'].sum().reset_index()
    sns.lineplot(data=daily_rev, x='date', y='revenue', ax=axes[1, 0])
    axes[1, 0].set_title('Daily Revenue Trend')
    
    # Plot 4: Spend Distribution
    spend_dist = df.groupby('platform')['spend'].sum()
    axes[1, 1].pie(spend_dist, labels=spend_dist.index, autopct='%1.1f%%')
    axes[1, 1].set_title('Spend Distribution')
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path)
    plt.close()
