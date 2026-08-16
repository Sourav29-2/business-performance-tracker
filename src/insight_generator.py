import pandas as pd
from typing import List
import os

def generate_campaign_insights(df: pd.DataFrame) -> List[str]:
    """Generates insights by comparing campaigns."""
    insights = []
    
    if 'campaign_name' not in df.columns or 'roas' not in df.columns:
        return insights
        
    campaign_group = df.groupby('campaign_name').agg({
        'roas': 'mean',
        'revenue': 'sum',
        'spend': 'sum'
    }).reset_index()
    
    top_campaign_roas = campaign_group.loc[campaign_group['roas'].idxmax()]
    avg_roas = campaign_group['roas'].mean()
    
    if top_campaign_roas['roas'] > avg_roas:
        pct_diff = ((top_campaign_roas['roas'] - avg_roas) / avg_roas) * 100
        insights.append(f"Campaign '{top_campaign_roas['campaign_name']}' achieved the highest ROAS of {top_campaign_roas['roas']:.2f}x, outperforming the average by {pct_diff:.1f}%.")
    
    return insights

def generate_platform_insights(df: pd.DataFrame) -> List[str]:
    """Generates insights by comparing platforms."""
    insights = []
    
    if 'platform' not in df.columns or 'cpa' not in df.columns:
        return insights
        
    platform_group = df.groupby('platform').agg({
        'cpa': 'mean',
        'conversions': 'sum'
    }).reset_index()
    
    best_cpa_platform = platform_group.loc[platform_group['cpa'].idxmin()]
    insights.append(f"Platform '{best_cpa_platform['platform']}' had the most efficient Cost Per Acquisition (CPA) at ${best_cpa_platform['cpa']:.2f}.")
    
    return insights

def generate_trend_insights(df: pd.DataFrame) -> List[str]:
    """Generates insights based on trends over time."""
    insights = []
    if 'date' not in df.columns or 'revenue' not in df.columns:
        return insights
        
    df_sorted = df.sort_values('date')
    if len(df_sorted) > 30:
        recent = df_sorted.tail(30)['revenue'].mean()
        previous = df_sorted.iloc[-60:-30]['revenue'].mean()
        if recent > previous:
            growth = ((recent - previous) / previous) * 100
            insights.append(f"Revenue is showing a positive trend, growing by {growth:.1f}% in the last 30 days compared to the previous period.")
        elif recent < previous:
            decline = ((previous - recent) / previous) * 100
            insights.append(f"Revenue is showing a declining trend, dropping by {decline:.1f}% in the last 30 days.")
            
    return insights

def generate_recommendations(df: pd.DataFrame) -> List[str]:
    """Generates actionable recommendations based on data."""
    recommendations = []
    
    if 'campaign_name' in df.columns and 'roas' in df.columns:
        campaign_group = df.groupby('campaign_name')['roas'].mean()
        bottom_campaign = campaign_group.idxmin()
        recommendations.append(f"Consider pausing or restructuring the '{bottom_campaign}' campaign, as it has the lowest ROAS.")
        
    if 'platform' in df.columns and 'cpa' in df.columns:
        platform_group = df.groupby('platform')['cpa'].mean()
        top_platform = platform_group.idxmin()
        recommendations.append(f"Reallocate budget towards '{top_platform}' to capitalize on its efficient CPA.")
        
    return recommendations

def generate_full_report(df: pd.DataFrame) -> str:
    """Combines all insights into a markdown report and saves it."""
    
    c_insights = generate_campaign_insights(df)
    p_insights = generate_platform_insights(df)
    t_insights = generate_trend_insights(df)
    recs = generate_recommendations(df)
    
    report_lines = [
        "# Business Performance Tracker - Weekly Report\n",
        "## Key Insights\n",
        "### Campaign Performance"
    ]
    for insight in c_insights:
        report_lines.append(f"- {insight}")
        
    report_lines.append("\n### Platform Performance")
    for insight in p_insights:
        report_lines.append(f"- {insight}")
        
    report_lines.append("\n### Trend Analysis")
    for insight in t_insights:
        report_lines.append(f"- {insight}")
        
    report_lines.append("\n## Recommendations\n")
    for rec in recs:
        report_lines.append(f"- {rec}")
        
    report_content = "\n".join(report_lines)
    
    os.makedirs('reports', exist_ok=True)
    with open('reports/weekly_report.md', 'w') as f:
        f.write(report_content)
        
    return report_content
