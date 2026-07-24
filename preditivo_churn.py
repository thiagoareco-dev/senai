import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# X = uso mensal, suporte acionado, tempo de contrato, atraso
X = np.array([[10,0,24,0],[3,2,4,1],[8,1,18,0],
              [1,5,2,2],[7,0,20,0],[2,3,5,1]])
y = np.array([0,1,0,1,0,1])  # 1 = cancelou

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.33, random_state=42)

# Pipeline organiza escala + modelo em um único fluxo
pipeline = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression())])
pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)

print(classification_report(y_test, y_pred))
