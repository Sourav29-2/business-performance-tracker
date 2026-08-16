import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import os
from datetime import datetime, timedelta

# --- Page Configuration ---
st.set_page_config(
    page_title='Business Performance Tracker',
    page_icon='📈',
    layout='wide',
    initial_sidebar_state='expanded'
)

# --- Professional Color Palette ---
COLORS = ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#4facfe', '#00f2fe']

# --- Custom CSS ---
st.markdown("""
<style>
    /* Metric Card Styling */
    div[data-testid="metric-container"] {
        background-color: rgba(28, 30, 38, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 15px 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* Expander Styling */
    .streamlit-expanderHeader {
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    /* General Text */
    .stMarkdown p {
        font-size: 1.05rem;
    }
</style>
""", unsafe_allow_html=True)

# --- Helper Functions ---
@st.cache_data
def load_data() -> pd.DataFrame:
    """Loads and preprocesses the ad campaigns data."""
    # Try different potential data locations
    current_dir = Path(__file__).parent
    project_root = current_dir.parent
    
    data_paths = [
        project_root / "data" / "cleaned" / "ad_campaigns_cleaned.csv",
        project_root / "data" / "raw" / "ad_campaigns.csv",
        current_dir / "data" / "cleaned" / "ad_campaigns_cleaned.csv",
        current_dir / "data" / "raw" / "ad_campaigns.csv",
    ]
    
    df = None
    for path in data_paths:
        if path.exists():
            try:
                df = pd.read_csv(path)
                break
            except Exception as e:
                st.warning(f"Failed to read {path}: {e}")
                
    if df is None:
        return pd.DataFrame()
        
    # Data Cleaning and Type Conversion
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'])
        
    # Calculate derived metrics if missing
    if 'ctr' not in df.columns and all(col in df.columns for col in ['clicks', 'impressions']):
        df['ctr'] = np.where(df['impressions'] > 0, (df['clicks'] / df['impressions']) * 100, 0)
        
    if 'roas' not in df.columns and all(col in df.columns for col in ['revenue', 'spend']):
        df['roas'] = np.where(df['spend'] > 0, df['revenue'] / df['spend'], 0)
        
    return df

def calculate_kpis(df: pd.DataFrame, previous_df: pd.DataFrame) -> dict:
    """Calculates Key Performance Indicators and their period-over-period changes."""
    kpis = {}
    
    if df.empty:
        return kpis
        
    # Current period metrics
    kpis['total_revenue'] = df['revenue'].sum() if 'revenue' in df.columns else 0
    kpis['total_spend'] = df['spend'].sum() if 'spend' in df.columns else 0
    
    total_impressions = df['impressions'].sum() if 'impressions' in df.columns else 0
    total_clicks = df['clicks'].sum() if 'clicks' in df.columns else 0
    kpis['avg_ctr'] = (total_clicks / total_impressions * 100) if total_impressions > 0 else 0
    
    kpis['roas'] = (kpis['total_revenue'] / kpis['total_spend']) if kpis['total_spend'] > 0 else 0
    
    # Previous period metrics for delta
    if not previous_df.empty:
        prev_revenue = previous_df['revenue'].sum() if 'revenue' in previous_df.columns else 0
        prev_spend = previous_df['spend'].sum() if 'spend' in previous_df.columns else 0
        
        prev_impressions = previous_df['impressions'].sum() if 'impressions' in previous_df.columns else 0
        prev_clicks = previous_df['clicks'].sum() if 'clicks' in previous_df.columns else 0
        prev_ctr = (prev_clicks / prev_impressions * 100) if prev_impressions > 0 else 0
        
        prev_roas = (prev_revenue / prev_spend) if prev_spend > 0 else 0
        
        # Calculate percentage changes
        kpis['revenue_delta'] = ((kpis['total_revenue'] - prev_revenue) / prev_revenue * 100) if prev_revenue > 0 else 0
        kpis['spend_delta'] = ((kpis['total_spend'] - prev_spend) / prev_spend * 100) if prev_spend > 0 else 0
        kpis['ctr_delta'] = kpis['avg_ctr'] - prev_ctr  # Absolute change for percentages
        kpis['roas_delta'] = kpis['roas'] - prev_roas
    else:
        kpis['revenue_delta'] = kpis['spend_delta'] = kpis['ctr_delta'] = kpis['roas_delta'] = 0
        
    return kpis

# --- Main Dashboard Application ---
def main():
    # --- Sidebar ---
    st.sidebar.title("📈 Business Performance Tracker")
    
    with st.spinner("Loading data..."):
        raw_df = load_data()
        
    if raw_df.empty:
        st.error("Data file not found or is empty. Please ensure 'data/raw/ad_campaigns.csv' or 'data/cleaned/ad_campaigns_cleaned.csv' exists.")
        st.info("Waiting for data pipelines to complete...")
        return
        
    # Filters
    st.sidebar.subheader("Filters")
    
    # Date Filter
    min_date = raw_df['date'].min().date()
    max_date = raw_df['date'].max().date()
    
    date_range = st.sidebar.date_input(
        "Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    if len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = date_range[0], max_date
        
    # Categorical Filters
    available_platforms = raw_df['platform'].unique().tolist() if 'platform' in raw_df.columns else []
    selected_platforms = st.sidebar.multiselect("Platforms", available_platforms, default=available_platforms)
    
    available_campaigns = raw_df['campaign_name'].unique().tolist() if 'campaign_name' in raw_df.columns else []
    selected_campaigns = st.sidebar.multiselect("Campaigns", available_campaigns, default=available_campaigns)
    
    available_creatives = raw_df['creative_type'].unique().tolist() if 'creative_type' in raw_df.columns else []
    selected_creatives = st.sidebar.multiselect("Creative Types", available_creatives, default=available_creatives)
    
    available_regions = raw_df['region'].unique().tolist() if 'region' in raw_df.columns else []
    selected_regions = st.sidebar.multiselect("Regions", available_regions, default=available_regions)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
        **About**
        
        This dashboard tracks cross-platform advertising campaign performance. 
        It provides actionable insights on spend efficiency and ROI.
    """)
    
    # Apply Filters
    mask = (
        (raw_df['date'].dt.date >= start_date) & 
        (raw_df['date'].dt.date <= end_date)
    )
    
    if selected_platforms:
        mask &= raw_df['platform'].isin(selected_platforms)
    if selected_campaigns:
        mask &= raw_df['campaign_name'].isin(selected_campaigns)
    if selected_creatives:
        mask &= raw_df['creative_type'].isin(selected_creatives)
    if selected_regions:
        mask &= raw_df['region'].isin(selected_regions)
        
    df = raw_df[mask]
    
    # Calculate previous period for deltas
    period_length = end_date - start_date
    prev_start = start_date - period_length - timedelta(days=1)
    prev_end = start_date - timedelta(days=1)
    
    prev_mask = (
        (raw_df['date'].dt.date >= prev_start) & 
        (raw_df['date'].dt.date <= prev_end)
    )
    if selected_platforms: prev_mask &= raw_df['platform'].isin(selected_platforms)
    if selected_campaigns: prev_mask &= raw_df['campaign_name'].isin(selected_campaigns)
    if selected_creatives: prev_mask &= raw_df['creative_type'].isin(selected_creatives)
    if selected_regions: prev_mask &= raw_df['region'].isin(selected_regions)
    
    prev_df = raw_df[prev_mask]
    
    if df.empty:
        st.warning("No data available for the selected filters.")
        return
        
    kpis = calculate_kpis(df, prev_df)
    
    # --- Main Content ---
    st.title("Business Performance Tracker")
    st.markdown("Monitor key advertising metrics across platforms and campaigns.")
    
    # Row 1: KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Revenue", 
            f"${kpis.get('total_revenue', 0):,.2f}", 
            f"{kpis.get('revenue_delta', 0):.1f}%"
        )
    with col2:
        st.metric(
            "Total Spend", 
            f"${kpis.get('total_spend', 0):,.2f}", 
            f"{kpis.get('spend_delta', 0):.1f}%",
            delta_color="inverse"  # Higher spend is usually 'bad'
        )
    with col3:
        st.metric(
            "Average CTR", 
            f"{kpis.get('avg_ctr', 0):.2f}%", 
            f"{kpis.get('ctr_delta', 0):.2f}%"
        )
    with col4:
        st.metric(
            "Overall ROAS", 
            f"{kpis.get('roas', 0):.2f}x", 
            f"{kpis.get('roas_delta', 0):.2f}x"
        )
        
    st.divider()
    
    # Row 2: Trend Charts
    st.subheader("Performance Trends")
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue & Spend Over Time
        daily_perf = df.groupby('date')[['revenue', 'spend']].sum().reset_index()
        
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(x=daily_perf['date'], y=daily_perf['revenue'], 
                                     mode='lines+markers', name='Revenue',
                                     line=dict(color=COLORS[0], width=3)))
        fig_trend.add_trace(go.Scatter(x=daily_perf['date'], y=daily_perf['spend'], 
                                     mode='lines+markers', name='Spend',
                                     line=dict(color=COLORS[3], width=3)))
        fig_trend.update_layout(title="Revenue vs Spend Over Time", 
                              hovermode='x unified',
                              plot_bgcolor='rgba(0,0,0,0)',
                              paper_bgcolor='rgba(0,0,0,0)',
                              legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        st.plotly_chart(fig_trend, use_container_width=True)
        
    with col2:
        # CTR Trend Over Time
        daily_ctr = df.groupby('date').apply(
            lambda x: (x['clicks'].sum() / x['impressions'].sum() * 100) if x['impressions'].sum() > 0 else 0
        ).reset_index(name='ctr')
        
        fig_ctr = px.line(daily_ctr, x='date', y='ctr', title="Average CTR Over Time",
                         color_discrete_sequence=[COLORS[1]])
        fig_ctr.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                             yaxis_title="CTR (%)")
        st.plotly_chart(fig_ctr, use_container_width=True)
        
    st.divider()
    
    # Row 3: Comparisons
    st.subheader("Campaign & Platform Analysis")
    col1, col2 = st.columns(2)
    
    with col1:
        # Campaign Performance Comparison
        camp_perf = df.groupby('campaign_name')['revenue'].sum().sort_values(ascending=True).reset_index()
        fig_camp = px.bar(camp_perf, y='campaign_name', x='revenue', orientation='h',
                         title="Revenue by Campaign", color_discrete_sequence=[COLORS[4]])
        fig_camp.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_camp, use_container_width=True)
        
    with col2:
        # Platform Spend Distribution
        plat_spend = df.groupby('platform')['spend'].sum().reset_index()
        fig_plat = px.pie(plat_spend, values='spend', names='platform', hole=0.4,
                         title="Spend Distribution by Platform",
                         color_discrete_sequence=COLORS)
        fig_plat.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_plat, use_container_width=True)
        
    st.divider()
    
    # Row 4: Detailed Analysis
    st.subheader("Detailed Performance Breakdown")
    col1, col2 = st.columns(2)
    
    with col1:
        # Creative Type Performance
        if 'creative_type' in df.columns:
            creative_ctr = df.groupby(['platform', 'creative_type']).apply(
                lambda x: (x['clicks'].sum() / x['impressions'].sum() * 100) if x['impressions'].sum() > 0 else 0
            ).reset_index(name='ctr')
            
            fig_creative = px.bar(creative_ctr, x='platform', y='ctr', color='creative_type', barmode='group',
                                title="CTR by Creative Type & Platform",
                                color_discrete_sequence=COLORS)
            fig_creative.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                                     yaxis_title="CTR (%)")
            st.plotly_chart(fig_creative, use_container_width=True)
        else:
            st.info("Creative Type data not available.")
            
    with col2:
        # Regional Performance
        if 'region' in df.columns:
            reg_perf = df.groupby('region')['revenue'].sum().reset_index().sort_values('revenue', ascending=False)
            fig_reg = px.bar(reg_perf, x='region', y='revenue',
                           title="Revenue by Region", color_discrete_sequence=[COLORS[2]])
            fig_reg.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_reg, use_container_width=True)
        else:
            st.info("Region data not available.")
            
    st.divider()
    
    # Row 5: Insights Panel
    st.subheader("Automated Insights")
    with st.expander("View AI-Generated Insights & Recommendations", expanded=True):
        if 'campaign_name' in df.columns and 'roas' in df.columns:
            camp_roas = df.groupby('campaign_name').apply(
                lambda x: x['revenue'].sum() / x['spend'].sum() if x['spend'].sum() > 0 else 0
            ).reset_index(name='roas').sort_values('roas', ascending=False)
            
            top_3 = camp_roas.head(3)['campaign_name'].tolist()
            bottom_3 = camp_roas.tail(3)['campaign_name'].tolist()
            
            plat_roas = df.groupby('platform').apply(
                lambda x: x['revenue'].sum() / x['spend'].sum() if x['spend'].sum() > 0 else 0
            ).reset_index(name='roas').sort_values('roas', ascending=False)
            
            best_plat = plat_roas.iloc[0]['platform'] if not plat_roas.empty else "N/A"
            worst_plat = plat_roas.iloc[-1]['platform'] if not plat_roas.empty else "N/A"
            
            st.markdown(f"""
            * **Top Performers (by ROAS)**: The most efficient campaigns currently are **{', '.join(top_3)}**.
            * **Underperformers (by ROAS)**: Campaigns needing optimization are **{', '.join(bottom_3)}**.
            * **Platform Efficiency**: **{best_plat}** is yielding the highest return on ad spend, while **{worst_plat}** is underperforming.
            
            **Recommendations:**
            1. Consider reallocating budget from **{worst_plat}** to **{best_plat}** to maximize overall ROAS.
            2. Investigate the creative strategies used in **{top_3[0] if top_3 else 'the top campaign'}** and apply those learnings to the underperforming campaigns.
            3. Review the targeting parameters for **{bottom_3[0] if bottom_3 else 'the worst campaign'}** as it has the lowest efficiency.
            """)
        else:
            st.write("Insufficient data for detailed insights.")
            
    st.divider()
    
    # Row 6: Data Table
    st.subheader("Raw Data View")
    st.dataframe(df, use_container_width=True)
    
    # Download Button
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv,
        file_name='filtered_campaign_data.csv',
        mime='text/csv',
    )

if __name__ == "__main__":
    main()
