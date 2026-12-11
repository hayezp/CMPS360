# Page's Coffee Co.
# Assignment 8 Part 2

import pandas as pd
import streamlit as st
import altair as alt

# Configure the dashboard
st.set_page_config(
    page_title="Page's Coffee Co.",
    page_icon="☕",
    layout="wide"
)

# Display the dashboard title
st.title("☕ Page's Coffee Co.")
st.subheader("Sales Analytics Dashboard")

st.write("An overview of coffee sales from December 1-7, 2026.")
st.caption("Fictional sales data created for this assignment.")

# Load the sales dataset
df = pd.read_csv("coffee_sales.csv", keep_default_na=False)

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Unit Price"]

# Create interactive sidebar filters
st.sidebar.header("Filter Sales Data")
st.sidebar.write("Customize your sales overview below.")

selected_coffee = st.sidebar.multiselect(
    "Coffee Type",
    options=sorted(df["Coffee"].unique()),
    default=sorted(df["Coffee"].unique())
)

selected_temperature = st.sidebar.multiselect(
    "Temperature",
    options=["Hot", "Iced"],
    default=["Hot", "Iced"]
)

selected_size = st.sidebar.multiselect(
    "Size",
    options=["Small", "Medium", "Large"],
    default=["Small", "Medium", "Large"]
)

# Filter the sales data
filtered_df = df[
    (df["Coffee"].isin(selected_coffee)) &
    (df["Temperature"].isin(selected_temperature)) &
    (df["Size"].isin(selected_size))
]

# Check if any records match the filters
if filtered_df.empty:
    st.warning("No sales match your selections. Please adjust your filters.")
    st.stop()

# Calculate key performance indicators
total_revenue = filtered_df["Revenue"].sum()
total_drinks = filtered_df["Quantity"].sum()
average_price = total_revenue / total_drinks

best_seller = filtered_df.groupby("Coffee")["Quantity"].sum().idxmax()

# Display the key performance indicators
st.header("Sales Overview")

col1, col2 = st.columns(2)

col1.metric(
    "Total Revenue",
    f"${total_revenue:,.2f}",
    border=True
)

col2.metric(
    "Drinks Sold",
    total_drinks,
    border=True
)

col3, col4 = st.columns(2)

col3.metric(
    "Average Drink Price",
    f"${average_price:.2f}",
    border=True
)

with col4:
    with st.container(border=True):
        st.write("Best-Selling Coffee")
        st.subheader(best_seller)

st.divider()

# Calculate revenue by coffee type
coffee_revenue = filtered_df.groupby(
    "Coffee", as_index=False
)["Revenue"].sum()

# Calculate revenue by date
daily_revenue = filtered_df.groupby(
    "Date", as_index=False
)["Revenue"].sum()

daily_revenue["Date"] = pd.to_datetime(daily_revenue["Date"])

# Calculate hot and iced coffee sales
temperature_sales = filtered_df.groupby(
    "Temperature", as_index=False
)["Quantity"].sum()

temperature_sales["Percentage"] = (
    temperature_sales["Quantity"] / total_drinks
)

# Display sales charts
st.header("Sales Analysis")

# Horizontal bar chart
st.subheader("Revenue by Coffee Type")
st.caption("Compare how much revenue each coffee generates.")

bar_chart = alt.Chart(coffee_revenue).mark_bar(
    color="#8B5E3C",
    cornerRadiusEnd=4
).encode(
    x=alt.X(
        "Revenue:Q",
        title="Revenue ($)",
        axis=alt.Axis(format="$,.0f")
    ),
    y=alt.Y(
        "Coffee:N",
        title="Coffee Type",
        sort="-x",
        axis=alt.Axis(labelLimit=300)
    ),
    tooltip=[
        alt.Tooltip("Coffee:N", title="Coffee"),
        alt.Tooltip("Revenue:Q", format="$,.2f")
    ]
).properties(height=280)

st.altair_chart(bar_chart, width="stretch")

# Daily revenue line chart
st.subheader("Daily Revenue")
st.caption("Explore how sales change throughout the week.")

line_chart = alt.Chart(daily_revenue).mark_line(
    color="#B88655",
    point=True,
    strokeWidth=3
).encode(
    x=alt.X(
        "Date:T",
        title="Date",
        axis=alt.Axis(format="%b %d", labelAngle=0)
    ),
    y=alt.Y(
        "Revenue:Q",
        title="Revenue ($)",
        axis=alt.Axis(format="$,.0f")
    ),
    tooltip=[
        alt.Tooltip("Date:T", format="%B %d, %Y"),
        alt.Tooltip("Revenue:Q", format="$,.2f")
    ]
).properties(height=300)

st.altair_chart(line_chart, width="stretch")

# Hot versus iced coffee donut chart
st.subheader("Hot vs. Iced Coffee Sales")
st.caption("Explore customer drink preferences.")

donut_chart = alt.Chart(temperature_sales).mark_arc(
    innerRadius=70,
    outerRadius=120,
    cornerRadius=5
).encode(
    theta=alt.Theta("Quantity:Q"),
    color=alt.Color(
        "Temperature:N",
        scale=alt.Scale(
            domain=["Hot", "Iced"],
            range=["#8B5E3C", "#C9A47D"]
        ),
        legend=alt.Legend(title="Temperature")
    ),
    tooltip=[
        alt.Tooltip("Temperature:N"),
        alt.Tooltip("Quantity:Q", title="Drinks Sold"),
        alt.Tooltip("Percentage:Q", format=".1%")
    ]
).properties(height=300)

st.altair_chart(donut_chart, width="stretch")

# Display hot and iced coffee totals
hot_drinks = filtered_df.loc[
    filtered_df["Temperature"] == "Hot", "Quantity"
].sum()

iced_drinks = filtered_df.loc[
    filtered_df["Temperature"] == "Iced", "Quantity"
].sum()

hot_col, iced_col = st.columns(2)

hot_col.metric(
    "Hot Coffees Sold",
    f"{hot_drinks} ({hot_drinks / total_drinks:.1%})",
    border=True
)

iced_col.metric(
    "Iced Coffees Sold",
    f"{iced_drinks} ({iced_drinks / total_drinks:.1%})",
    border=True
)

st.divider()

# Display the sales data
st.header("Coffee Shop Sales Data")

st.caption(f"Displaying {len(filtered_df)} of {len(df)} sales records.")

st.dataframe(
    filtered_df,
    hide_index=True,
    column_config={
        "Unit Price": st.column_config.NumberColumn(
            "Unit Price",
            format="$%.2f"
        ),
        "Revenue": st.column_config.NumberColumn(
            "Revenue",
            format="$%.2f"
        )
    }
)

st.divider()
st.caption("Page's Coffee Co. | Have a brew-tiful day! ☕")