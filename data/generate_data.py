import pandas as pd
import numpy as np
import os

def generate_synthetic_data(num_rows=500, seed=42):
    """Generates synthetic ad campaign data and saves to CSV."""
    np.random.seed(seed)
    
    # Base configuration
    dates = pd.date_range(start="2024-01-01", end="2024-12-31")
    campaigns = ['Summer Sale', 'Brand Awareness', 'Product Launch', 'Holiday Special', 'App Install Drive']
    platforms = ['Google Ads', 'Meta Ads', 'Instagram Ads']
    ad_groups = ['Audience_A', 'Audience_B', 'Retarget']
    creative_types = ['Image', 'Video', 'Carousel']
    regions = ['North', 'South', 'East', 'West', 'Metro']
    
    data = []
    for _ in range(num_rows):
        date = np.random.choice(dates)
        campaign = np.random.choice(campaigns)
        platform = np.random.choice(platforms)
        ad_group = np.random.choice(ad_groups)
        creative = np.random.choice(creative_types)
        region = np.random.choice(regions)
        
        # Logic for values
        is_holiday = pd.to_datetime(date).month in [11, 12]
        
        # Impressions
        base_impressions = np.random.randint(1000, 50000)
        if is_holiday and campaign == 'Holiday Special':
            base_impressions = int(base_impressions * 1.5)
        
        # CTR
        base_ctr = np.random.uniform(0.01, 0.08)
        clicks = int(base_impressions * base_ctr)
        
        # Conversion rate
        conv_rate = np.random.uniform(0.02, 0.15)
        conversions = int(clicks * conv_rate)
        
        # CPC
        cpc = np.random.uniform(0.50, 3.00)
        spend = round(clicks * cpc, 2)
        
        # AOV
        aov = np.random.uniform(20.0, 150.0)
        revenue = round(conversions * aov, 2)
        
        data.append({
            'date': date,
            'campaign_name': campaign,
            'platform': platform,
            'impressions': base_impressions,
            'clicks': clicks,
            'conversions': conversions,
            'spend': spend,
            'revenue': revenue,
            'ad_group': ad_group,
            'creative_type': creative,
            'region': region
        })
        
    df = pd.DataFrame(data)
    
    # Introduce some nulls (~2%)
    for col in df.columns:
        if col != 'date':
            null_indices = np.random.choice(df.index, size=int(num_rows * 0.02), replace=False)
            df.loc[null_indices, col] = np.nan
            
    # Add some outliers
    outlier_idx = np.random.choice(df.index, size=min(5, num_rows), replace=False)
    df.loc[outlier_idx, 'spend'] = df.loc[outlier_idx, 'spend'] * 5
    
    outlier_idx = np.random.choice(df.index, size=min(5, num_rows), replace=False)
    df.loc[outlier_idx, 'revenue'] = df.loc[outlier_idx, 'revenue'] * 5
    
    # Save to CSV
    os.makedirs('data/raw', exist_ok=True)
    df.to_csv('data/raw/ad_campaigns.csv', index=False)
    print(f"Generated {len(df)} rows of data and saved to data/raw/ad_campaigns.csv")

if __name__ == "__main__":
    generate_synthetic_data(num_rows=600)
