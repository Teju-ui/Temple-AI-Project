import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

# 1. Load the data
df = pd.read_excel("data.xlsx")

# 2. Convert text (Monday, Sunny) into numbers the AI understands
maps = {
    'Day': {'Monday': 1, 'Tuesday': 2, 'Wednesday': 3, 'Thursday': 4, 'Friday': 5, 'Saturday': 6, 'Sunday': 7},
    'Weather': {'Sunny': 1, 'Cloudy': 2, 'Rainy': 3, 'Hot': 4},
    'Festival': {'No': 0, 'Yes': 1},
    'Holiday': {'No': 0, 'Yes': 1}
}

for col, mapping in maps.items():
    df[col] = df[col].map(mapping)

# 3. Define Inputs (X) and Answer (y)
X = df[['Day', 'Festival', 'Morning Visitor Count', 'Weather', 'Holiday']]
y = df['People Ate at Free Food Counter']

# 4. Train the AI
model = RandomForestRegressor()
model.fit(X, y)

# 5. Save the "Brain"
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Success! The AI has finished learning.")