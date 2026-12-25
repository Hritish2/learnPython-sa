import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


np.random.seed(42)

n_samples = 1000

x1 = np.random.normal(loc = 10, scale =2, size=n_samples)
x2 = np.random.normal(loc=50000, scale=100000, size = n_samples)

y = (x1 + (x2/100000) + np.random.normal(0,1,n_samples) > 15).astype(int)

x= pd.DataFrame({'feature_small' : x1, 'feature_large' : x2})

print ("---- Demonstrating the cheating model(leakage) ---")

bad_scaler =  StandardScaler()
x_leaked_scaled = bad_scaler.fit_transform(x)

x_tr_leak, x_te_leak, y_tr_leak, y_te_leak = train_test_split(x, y, test_size=0.2, random_state=42)

cheating_model = LogisticRegression()
cheating_model.fit(x_tr_leak, y_tr_leak)
cheating_score = cheating_model.score(x_te_leak, y_te_leak)

print(f"cheating model test accuracy (leaked): {cheating_score * 100:.2f}%")


print ("--- demonstrating the honest model-----")

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

honest_pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression())
])

honest_pipeline.fit(x_train,y_train)
honest_score = honest_pipeline.score(x_test, y_test)

print(f"actual model test accuracy: {honest_score * 100:.2f}%")