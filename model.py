import pandas as pd
from scipy.io import arff
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Load ARFF data
data, meta = arff.loadarff('Training Dataset.arff')  # Use the exact filename if not renamed
df = pd.DataFrame(data)

# Decode byte strings to strings (ARFF often has bytes)
df = df.applymap(lambda x: x.decode('utf-8') if isinstance(x, bytes) else x)

# Convert label to numeric (assuming 'Result' is the label column)
df['Result'] = df['Result'].map({'-1': 0, '1': 1})  # Adjust if labels are different

X = df.drop('Result', axis=1)
y = df['Result']

# Convert features to numeric (ARFF may have strings)
X = X.astype(float)  # Assuming all features are numeric; adjust if not

# Train a simple model to see important features
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Print feature importances (top ones for rules)
importances = model.feature_importances_
features = X.columns
for i in range(len(features)):
    print(f"{features[i]}: {importances[i]:.4f}")

print(f"Accuracy: {model.score(X_test, y_test):.4f}")