import streamlit as st
import pandas as pd
import random
from collections import defaultdict

st.set_page_config(page_title="Advanced Game AI", layout="centered")

st.title("🎯 Advanced Game Prediction AI")

# Load Data
df = pd.read_csv("Qus.CSV", header=None)
df.columns = ["Number"]
df = df.dropna()
df["Number"] = df["Number"].astype(int)

numbers = df["Number"].tolist()

# Build 2-step sequence model
sequence_model = defaultdict(list)

for i in range(len(numbers)-2):
    key = (numbers[i], numbers[i+1])
    sequence_model[key].append(numbers[i+2])

# Self Test
test_sample = random.sample(range(len(numbers)-2), 50)
correct = 0

for idx in test_sample:
    key = (numbers[idx], numbers[idx+1])
    actual = numbers[idx+2]

    if key in sequence_model:
        prediction = max(set(sequence_model[key]),
                         key=sequence_model[key].count)
        if prediction == actual:
            correct += 1

accuracy = (correct / 50) * 100

st.subheader(f"Model Self-Test Accuracy: {round(accuracy,2)}%")

# User Input
st.subheader("Enter Last Two Results")

col1, col2 = st.columns(2)
with col1:
    last1 = st.number_input("Second Last", min_value=0, max_value=9)
with col2:
    last2 = st.number_input("Last", min_value=0, max_value=9)

if st.button("Predict Next"):
    key = (last1, last2)

    if key in sequence_model:
        values = sequence_model[key]
        prediction = max(set(values), key=values.count)
    else:
        prediction = random.choice(numbers)

    size = "Big" if prediction >= 5 else "Small"

    st.success(f"Predicted Next: {prediction} ({size})")