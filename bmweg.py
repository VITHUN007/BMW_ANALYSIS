import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="BMW charts)",
    layout="wide"
)

st.title("BMW Used Car Visualizations")
st.markdown("Visualizations using only streamlit functions.")

try:
    df = pd.read_csv("bmw.csv")
    df.columns = df.columns.str.strip()
    
except FileNotFoundError:
    st.error("Error: 'bmw.csv' not found. Please ensure the file is in the same directory as this script.")
    st.stop()

st.markdown("----")
st.sidebar.header("Filter Options")

transmission_options = df['transmission'].unique().tolist()
selected_transmissions = st.sidebar.multiselect(
    'Select Transmission Type(s):',
    options=transmission_options,
    default=transmission_options 
)

fuel_options = df['fuelType'].unique().tolist()
selected_fuel = st.sidebar.multiselect(
    'Select Fuel Type(s):',
    options=fuel_options,
    default=fuel_options 
)

min_price = int(df['price'].min())
max_price = int(df['price'].max())
price_range = st.sidebar.slider(
    'Select Price Range (£):',
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price) 
)

df_filtered = df[
    (df['transmission'].isin(selected_transmissions)) &
    (df['fuelType'].isin(selected_fuel)) &
    (df['price'] >= price_range[0]) &
    (df['price'] <= price_range[1])
]

if df_filtered.empty:
    st.warning("No data matches the selected filters. Please adjust the sidebar options.")
    st.stop()

st.markdown("---")

st.header("1. Bar Chart: Car Count by Fuel Type")
st.markdown("Shows the total number of vehicles for each fuel type.")
fuel_counts = df['fuelType'].value_counts().reset_index()
fuel_counts.columns = ['fuelType', 'count']
st.bar_chart(fuel_counts.set_index('fuelType'), use_container_width=True)


st.markdown("---")


st.header("2. Plotly Chart: Price vs. Mileage")
st.markdown("Uses Plotly for an interactive scatter plot.")

scatter_fig = px.scatter(
    df_filtered,
    x="mileage",
    y="price",
    color="fuelType",
    size="engineSize",
    hover_name="model",
    title="Car Price (£) vs. Mileage (Miles)",
    labels={"mileage": "Mileage (Miles)", "price": "Price (£)"}
)

st.plotly_chart(scatter_fig, use_container_width=True)
st.markdown("---")


st.header("3. Line Chart: Average Price Trend Over the Years")
st.markdown("Uses the built-in function to show price trends.")
price_trend = df.groupby('year')['price'].mean().reset_index()
price_trend.columns = ['year', 'average_price']
st.line_chart(price_trend.set_index('year'), use_container_width=True)

st.markdown("---")

st.header("4. Pie Chart: Fuel Type Distribution")
st.markdown("Uses to show the percentage breakdown of car count by fuel type.")
fuel_counts = df_filtered['fuelType'].value_counts().reset_index()
fuel_counts.columns = ['fuelType', 'count']

pie_fig = px.pie(
    fuel_counts,
    names='fuelType',
    values='count',
    title='Distribution of BMWs by Fuel Type',
    hole=.3
)

st.plotly_chart(pie_fig, use_container_width=True)

st.markdown("---")

# Network URL: http://192.168.32.221:8501

