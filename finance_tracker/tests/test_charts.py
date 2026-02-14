import pytest
import os
import shutil
from finance_tracker.reports.charts import ChartGenerator

@pytest.fixture
def temp_export_dir():
    dir_path = "test_exports"
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)
    os.makedirs(dir_path)
    yield dir_path
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)

def test_pie_chart(temp_export_dir):
    generator = ChartGenerator(export_dir=temp_export_dir)
    data = {"Food": 100.0, "Rent": 500.0}
    
    filepath = generator.generate_pie_chart(data, "Test Pie", "pie.png")
    
    assert os.path.exists(filepath)
    assert filepath.endswith("pie.png")

def test_bar_chart(temp_export_dir):
    generator = ChartGenerator(export_dir=temp_export_dir)
    data = {"Jan": 100.0, "Feb": 120.0}
    
    filepath = generator.generate_bar_chart(data, "Test Bar", "Month", "Amount", "bar.png")
    
    assert os.path.exists(filepath)

def test_trend_chart(temp_export_dir):
    generator = ChartGenerator(export_dir=temp_export_dir)
    dates = ["2023-01-01", "2023-02-01"]
    values = [100.0, 150.0]
    
    filepath = generator.generate_trend_chart(dates, values, "Test Trend", "trend.png")
    
    assert os.path.exists(filepath)

def test_forecast_chart(temp_export_dir):
    generator = ChartGenerator(export_dir=temp_export_dir)
    historical = [100.0, 110.0, 120.0, 130.0] # Clear upward trend
    
    filepath = generator.generate_forecast_chart(historical, 3, "forecast.png")
    
    assert os.path.exists(filepath)
