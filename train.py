import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

data = pd.read_csv('data.csv') # .csv dosyasını okudu.
print("data.csv dosyası okundu.")

X = data.drop('Key Pressed', axis=1) # Göz Sensör verisi
y = data['Key Pressed'] # Karar verisi
print("Veriler ayrıldı. X: sensör verisi y: karar verisi. y=f(x)")

model = DecisionTreeClassifier(max_depth=10)
model.fit(X, y) # X verisine göre y verisini tahmin etmeye çalış.
print("Model eğitildi")

joblib.dump(model, 'ai_model.pkl') # Bu eğitilmiş modeli ai_model.pkl dosyasına kaydettik.
print("Model, ai_model_pkl dosyasına başarıyla kaydedildi.")