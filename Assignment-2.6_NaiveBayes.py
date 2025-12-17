from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import LabelEncoder

# Dataset
X = [['Young', 'Low'], ['Young', 'Medium'], ['Middle', 'Medium'],
     ['Old', 'High'], ['Old', 'Low']]
y = ['No', 'No', 'Yes', 'Yes', 'Yes']

# Encoding
le1, le2, le3 = LabelEncoder(), LabelEncoder(), LabelEncoder()
X1 = le1.fit_transform([i[0] for i in X])
X2 = le2.fit_transform([i[1] for i in X])
X_encoded = list(zip(X1, X2))
y_encoded = le3.fit_transform(y)

# Model
model = GaussianNB()
model.fit(X_encoded, y_encoded)

# Prediction
test = [[le1.transform(['Young'])[0], le2.transform(['Medium'])[0]]]
result = model.predict(test)

print("Prediction:", le3.inverse_transform(result)[0])
