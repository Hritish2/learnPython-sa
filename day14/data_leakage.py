import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

data = pd.DataFrame({
    'monthly_usage_hours' : [45, 12, 38, 5, 50, 8, 41, 6],
    'support_ticket_opened' : [1, 5, 0, 8, 1, 6, 2, 9],

    'cancellation_refund_amount' : [0.0, 150.0, 0.0, 200.0, 0.0, 120.0, 0.0, 180.0],
    'churned' : [0,1,0,1,0,1,0,1]
})

x_leaky = data[['monthly_usage_hours', 'support_ticket_opened', 'cancellation_refund_amount']]
y = data['churned']

x_train_l, x_test_l, y_train_l, y_test_l = train_test_split(x_leaky, y, test_size=0.25, random_state=42)

leaky_pipeline = Pipeline([
    ('scaler', MinMaxScaler()),
    ('classifier', LogisticRegression(alpha=0.1, max_iter=1000))
])

leaky_pipeline.fit(x_train_l,y_train_l)
leaky_score = leaky_pipeline.score(x_test_l, y_test_l)

print(f"leaky model test accuracy: {leaky_score * 100:.2f}%")


print ("--- No leaking ---")
x_no_leaky = data[['monthly_usage_hours', 'support_ticket_opened']]
y_data = data['churned']

x_train, x_test, y_train, y_test = train_test_split(x_no_leaky, y_data, test_size=0.25, random_state=42)

pipeline = Pipeline([
    ('scaler', MinMaxScaler()),
    ('classifier', LogisticRegression(alpha=0.1, max_iter=1000))
])
pipeline.fit(x_train,y_train)
score = pipeline.score(x_test, y_test)

print(f"acutual model test accuracy: {score * 100:.2f}%")
