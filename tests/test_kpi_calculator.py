import pytest
import pandas as pd
import numpy as np
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.kpi_calculator import (
    calculate_ctr, calculate_cpc, calculate_cpa, calculate_roas,
    calculate_conversion_rate, calculate_all_kpis, get_kpi_summary
)

@pytest.fixture
def sample_data():
    return pd.DataFrame({
        'impressions': [1000, 2000, 0],
        'clicks': [100, 50, 0],
        'conversions': [10, 5, 0],
        'spend': [50.0, 100.0, 0.0],
        'revenue': [200.0, 150.0, 0.0]
    })

def test_calculate_ctr(sample_data):
    ctr = calculate_ctr(sample_data)
    assert len(ctr) == 3
    assert ctr[0] == 10.0  # 100/1000 * 100
    assert ctr[1] == 2.5   # 50/2000 * 100
    assert ctr[2] == 0.0   # division by zero case

def test_calculate_cpc(sample_data):
    cpc = calculate_cpc(sample_data)
    assert cpc[0] == 0.5   # 50/100
    assert cpc[1] == 2.0   # 100/50
    assert cpc[2] == 0.0

def test_calculate_cpa(sample_data):
    cpa = calculate_cpa(sample_data)
    assert cpa[0] == 5.0   # 50/10
    assert cpa[1] == 20.0  # 100/5
    assert cpa[2] == 0.0

def test_calculate_roas(sample_data):
    roas = calculate_roas(sample_data)
    assert roas[0] == 4.0  # 200/50
    assert roas[1] == 1.5  # 150/100
    assert roas[2] == 0.0

def test_calculate_conversion_rate(sample_data):
    cr = calculate_conversion_rate(sample_data)
    assert cr[0] == 10.0   # 10/100 * 100
    assert cr[1] == 10.0   # 5/50 * 100
    assert cr[2] == 0.0

def test_calculate_all_kpis(sample_data):
    df_kpi = calculate_all_kpis(sample_data)
    assert 'ctr' in df_kpi.columns
    assert 'cpc' in df_kpi.columns
    assert 'cpa' in df_kpi.columns
    assert 'roas' in df_kpi.columns
    assert 'conversion_rate' in df_kpi.columns
    assert df_kpi['ctr'][0] == 10.0

def test_get_kpi_summary(sample_data):
    summary = get_kpi_summary(sample_data)
    assert summary['total_spend'] == 150.0
    assert summary['total_revenue'] == 350.0
    assert summary['avg_ctr'] == 5.0  # (150 / 3000) * 100
    assert summary['overall_roas'] == pytest.approx(2.333, 0.01) # 350 / 150
