import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# Title
# ---------------------------
st.title("🌊 FloatChat - AI Ocean Data Chatbot")

st.write("Ask a question (example: show temperature vs depth)")

# ---------------------------
# Sample Ocean Data
# ---------------------------
data = {
    "Latitude": [10, 12, 14, 16, 18, 20, 22, 24],
    "Longitude": [70, 72, 74, 76, 78, 80, 82, 84],
    "Depth": [0, 50, 100, 200, 500, 1000, 1500, 2000],
    "Temperature": [28, 27, 26, 24, 20, 15, 10, 5],
    "Salinity": [35, 35.1, 35.2, 35.4, 35.6, 35.8, 36, 36.2]
}

df = pd.DataFrame(data)

# ---------------------------
# User Input
# ---------------------------
question = st.text_input("Ask your question here")

# ---------------------------
# Example Questions
# ---------------------------
st.write("Try asking:")
st.write("- show temperature data")
st.write("- show salinity data")
st.write("- show float data")
st.write("- show temperature vs depth")

# ---------------------------
# Chatbot Logic
# ---------------------------
if question:

    question = question.lower()

    # Show Full Data
    if "float" in question or "data" in question:
        st.success("Here is the float data you requested")
        st.dataframe(df)

    # Temperature Graph
    elif "temperature vs depth" in question:
        st.success("Showing Temperature vs Depth graph")
        plt.figure()
        plt.plot(df["Depth"], df["Temperature"])
        plt.xlabel("Depth")
        plt.ylabel("Temperature")
        plt.title("Temperature vs Depth")
        st.pyplot(plt)

    # Show Temperature Only
    elif "temperature" in question:
        st.success("Here is the temperature data")
        st.dataframe(df[["Depth", "Temperature"]])

    # Show Salinity Only
    elif "salinity" in question:
        st.success("Here is the salinity data")
        st.dataframe(df[["Depth", "Salinity"]])

    else:
        st.warning("Sorry, I didn't understand the question. Try using temperature, salinity, depth, or float data.")

# ---------------------------
# Always Show Data Table Below
# ---------------------------
st.write("Ocean Dataset")
st.dataframe(df)