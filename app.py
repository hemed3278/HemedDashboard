# app.py
import streamlit as st
import pandas as pd
import plotly.express as px

# Title
st.title("My Interactive Dashboard")

# Sample data
data = {
    "Country": ["Kenya", "Kenya", "Kenya", "Uganda", "Uganda", "Uganda"],
    "Year": [2020, 2021, 2022, 2020, 2021, 2022],
    "Product": ["A", "B", "C", "A", "B", "C"],
    "Sales": [100, 200, 300, 150, 250, 350]
}

df = pd.DataFrame(data)

# Sidebar filters
st.sidebar.header("Filters")
country = st.sidebar.selectbox("Select Country", df['Country'].unique())
year_range = st.sidebar.slider(
    "Select Year Range",
    int(df['Year'].min()),
    int(df['Year'].max()),
    (int(df['Year'].min()), int(df['Year'].max()))
)

# Filter data
filtered_df = df[(df['Country'] == country) & (
    df['Year'] >= year_range[0]) & (df['Year'] <= year_range[1])]

# Display metrics
st.metric("Total Sales", filtered_df['Sales'].sum())
st.metric("Average Sales", round(filtered_df['Sales'].mean(), 2))

# Bar chart
fig_bar = px.bar(filtered_df, x='Product', y='Sales',
                 color='Product', title=f"Sales by Product in {country}")
st.plotly_chart(fig_bar)

# Line chart
fig_line = px.line(filtered_df.groupby('Year')['Sales'].sum().reset_index(
), x='Year', y='Sales', title=f"Sales Trend over Years in {country}")
st.plotly_chart(fig_line)
