from typing import List, Tuple
import math

class Forecaster:
    """Base class for forecasting algorithms."""
    def predict(self, data: List[float], steps: int) -> List[float]:
        raise NotImplementedError

class MovingAverageForecaster(Forecaster):
    def __init__(self, window_size: int = 3):
        self.window_size = window_size

    def predict(self, data: List[float], steps: int) -> List[float]:
        """
        Predicts future values using Simple Moving Average.
        Note: SMA flattens out to a constant value if used recursively without trend.
        For expenses, this predicts the 'expected average' level.
        """
        if not data:
            return []

        predictions = []
        current_data = list(data)

        for _ in range(steps):
            # Take last 'window_size' elements
            window = current_data[-self.window_size:]
            avg = sum(window) / len(window)
            predictions.append(avg)
            current_data.append(avg)

        return predictions

class LinearRegressionForecaster(Forecaster):
    def predict(self, data: List[float], steps: int) -> List[float]:
        """
        Predicts future values using Linear Regression (Least Squares).
        """
        if not data:
            return []

        n = len(data)
        x = list(range(n))
        y = data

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

        # Generate future x values
        future_x = list(range(n, n + steps))
        predictions = [m * xi + c for xi in future_x]
        
        return predictions
