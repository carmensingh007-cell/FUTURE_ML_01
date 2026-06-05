import streamlit as st
import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

st.title("Sales Forecast Dashboard")
uploaded = st.file_uploader("Upload your sales CSV", type=['csv'])
if uploaded:
    df = pd.read_csv(uploaded, parse_dates=['date'])
    df = df.rename(columns={'date':'ds', 'sales':'y'})
    model = Prophet()
    model.fit(df)
    future = model.make_future_dataframe(90)
    forecast = model.predict(future)
    fig = model.plot(forecast)
    st.pyplot(fig)