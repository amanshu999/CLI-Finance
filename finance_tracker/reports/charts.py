import matplotlib.pyplot as plt
import os
from typing import Dict, List, Tuple
from datetime import datetime, timedelta
import collections

# Ensure headless backend for server environments
import matplotlib
matplotlib.use('Agg')

class ChartGenerator:
    def __init__(self, export_dir: str = "exports"):
        self.export_dir = export_dir
        if not os.path.exists(self.export_dir):
            os.makedirs(self.export_dir)

    def generate_pie_chart(self, data: Dict[str, float], title: str, filename: str) -> str:
        """
        Generates a pie chart for category distribution.
        data: {Category Name: Amount}
        """
        labels = list(data.keys())
        sizes = list(data.values())
        
        plt.figure(figsize=(10, 6))
        plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
        plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
        plt.title(title)
        
        filepath = os.path.join(self.export_dir, filename)
        plt.savefig(filepath)
        plt.close()
        return filepath

    def generate_bar_chart(self, data: Dict[str, float], title: str, xlabel: str, ylabel: str, filename: str) -> str:
        """
        Generates a bar chart.
        data: {Category Name: Amount}
        """
        categories = list(data.keys())
        values = list(data.values())
        
        plt.figure(figsize=(10, 6))
        plt.bar(categories, values, color='skyblue')
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title(title)
        
        filepath = os.path.join(self.export_dir, filename)
        plt.savefig(filepath)
        plt.close()
        return filepath

    def generate_trend_chart(self, dates: List[str], values: List[float], title: str, filename: str) -> str:
        """
        Generates a line chart for trends.
        """
        plt.figure(figsize=(10, 6))
        plt.plot(dates, values, marker='o', linestyle='-', color='b')
        plt.title(title)
        plt.xlabel("Date")
        plt.ylabel("Amount")
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        filepath = os.path.join(self.export_dir, filename)
        plt.savefig(filepath)
        plt.close()
        return filepath

    def generate_forecast_chart(self, historical_data: List[float], months_to_forecast: int, filename: str) -> str:
        """
        Generates a chart with historical data and a simple linear forecast.
        historical_data: List of monthly totals (ordered by time).
        """
        if not historical_data:
            return ""

        # Simple Linear Regression (y = mx + c)
        n = len(historical_data)
        x = list(range(n))
        y = historical_data
        
        # Calculate slope (m) and intercept (c)
        if n > 1:
            mean_x = sum(x) / n
            mean_y = sum(y) / n
            
            numer = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
            denom = sum((xi - mean_x) ** 2 for xi in x)
            
            m = numer / denom if denom != 0 else 0
            c = mean_y - (m * mean_x)
        else:
            m = 0
            c = y[0]

        # Generate Forecast
        forecast_x = list(range(n, n + months_to_forecast))
        forecast_y = [m * xi + c for xi in forecast_x]
        
        # Plot
        plt.figure(figsize=(10, 6))
        plt.plot(x, y, label='Historical', marker='o')
        plt.plot(forecast_x, forecast_y, label='Forecast', linestyle='--', marker='x', color='red')
        
        plt.title(f"Forecast ({months_to_forecast} Months)")
        plt.xlabel("Month Index")
        plt.ylabel("Amount")
        plt.legend()
        plt.grid(True)
        
        filepath = os.path.join(self.export_dir, filename)
        plt.savefig(filepath)
        plt.close()
        return filepath
