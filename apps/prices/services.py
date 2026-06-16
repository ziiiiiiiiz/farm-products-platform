import numpy as np
from sklearn.linear_model import LinearRegression
from .models import Price


def predict_price(product_id, future_months=3):
    prices = Price.objects.filter(
        product_id=product_id, retail_price__isnull=False
    ).order_by('record_date')[:12]

    if len(prices) < 6:
        return None

    y = np.array([float(p.retail_price) for p in prices]).reshape(-1, 1)
    x = np.array(range(1, len(y) + 1)).reshape(-1, 1)

    model = LinearRegression()
    model.fit(x, y)

    future_x = np.array(range(len(y) + 1, len(y) + future_months + 1)).reshape(-1, 1)
    future_y = model.predict(future_x)

    return {
        'months': ['预测' + str(i + 1) for i in range(future_months)],
        'values': [round(float(v[0]), 2) for v in future_y],
        'slope': round(float(model.coef_[0][0]), 4),
        'intercept': round(float(model.intercept_[0]), 2),
    }
