import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

data = pd.DataFrame({
    'cart_item_count': [
        3, 1, 5, 2, 4, 1, 6, 2, 3, 5,
        1, 4, 2, 6, 3, 1, 5, 2, 4, 3,
        6, 1, 2, 5, 4, 3, 1, 6, 2, 4
    ],

    'delivery_distance_km': [
        5.2, 12.5, 3.1, 8.4, 6.7, 15.2, 4.5, 9.1, 7.3, 2.8,
        11.4, 5.6, 13.2, 3.9, 8.7, 14.1, 4.2, 10.5, 6.1, 7.8,
        2.5, 12.1, 9.7, 3.5, 5.9, 8.2, 15.5, 4.8, 11.2, 6.4
    ],

    'customer_rating_after_delivery': [
        0, 4.5, 0, 4.0, 0, 3.5, 0, 4.8, 0, 4.2,
        5.0, 0, 3.8, 0, 4.5, 4.0, 0, 4.7, 0, 3.5,
        0, 4.2, 4.8, 0, 3.9, 0, 5.0, 0, 4.4, 0
    ],

    'was_cancelled': [
        1, 0, 1, 0, 1, 0, 1, 0, 1, 0,
        0, 1, 0, 1, 0, 0, 1, 0, 1, 0,
        1, 0, 0, 1, 0, 1, 0, 1, 0, 1
    ]
})

x_leaky = data[['cart_item_count', 'delivery_distance_km', 'customer_rating_after_delivery']]
y = data['was_cancelled']

x_train_l, x_test_l, y_train_l, y_test_l = train_test_split(x_leaky, y, test_size=0.25, random_state=42)

leaky_pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression())
])

leaky_pipeline.fit(x_train_l,y_train_l)
leaky_score = leaky_pipeline.score(x_test_l, y_test_l)

print(f"leaky model test accuracy: {leaky_score * 100:.2f}%")


print ("--- No leaking ---")
x_no_leaky = data[['cart_item_count', 'delivery_distance_km']]
y_data = data['was_cancelled']

x_train, x_test, y_train, y_test = train_test_split(x_no_leaky, y_data, test_size=0.25, random_state=42)

pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression())
])

pipeline.fit(x_train,y_train)
score = pipeline.score(x_test, y_test)

print(f"acutual model test accuracy: {score * 100:.2f}%")