import pytest
from finance_tracker.reports.forecasting import MovingAverageForecaster, LinearRegressionForecaster

def test_moving_average():
    forecaster = MovingAverageForecaster(window_size=3)
    data = [10.0, 20.0, 30.0]
    
    # Next value should be (10+20+30)/3 = 20
    predictions = forecaster.predict(data, steps=1)
    assert len(predictions) == 1
    assert predictions[0] == 20.0
    
    # Recursive check
    # Data became [10, 20, 30, 20]
    # Next is (20+30+20)/3 = 23.33...
    predictions_2 = forecaster.predict(data, steps=2)
    assert pytest.approx(predictions_2[1], 0.01) == 23.33

def test_linear_regression():
    forecaster = LinearRegressionForecaster()
    # Perfect linear trend y = 10x + 10 (idx 0 -> 10, idx 1 -> 20, idx 2 -> 30)
    data = [10.0, 20.0, 30.0]
    
    # Next (idx 3) should be 40
    predictions = forecaster.predict(data, steps=1)
    assert len(predictions) == 1
    assert pytest.approx(predictions[0], 0.01) == 40.0
    
    # Flat line
    data_flat = [10.0, 10.0, 10.0]
    pred_flat = forecaster.predict(data_flat, steps=1)
    assert pytest.approx(pred_flat[0], 0.01) == 10.0
