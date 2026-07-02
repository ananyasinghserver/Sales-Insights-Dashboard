import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(
    page_title="Sales Insights Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.stApp{
    background-color:#F5F7FA;
}

.main-title{
    background:linear-gradient(90deg,#1E3A8A,#2563EB);
    padding:25px;
    border-radius:15px;
    text-align:center;
    color:white;
    font-size:40px;
    font-weight:bold;
    box-shadow:0px 4px 10px rgba(0,0,0,0.2);
}

.subtitle{
    text-align:center;
    color:white;
    font-size:18px;
}

h2,h3{
    color:#1E3A8A;
}

[data-testid="stSidebar"]{
    background-color:#E8EEF7;
}

</style>
""", unsafe_allow_html=True)


# Title
st.markdown("""
<div class="main-title">

Sales Insights Dashboard

<div class="subtitle">

Interactive Business Analytics Platform

</div>

</div>
""", unsafe_allow_html=True)

st.write("")
st.divider()


# Load Dataset
df = pd.read_csv("SampleSuperstore.csv", encoding="latin1")


# Sidebar
st.sidebar.title("Dashboard Filters")

category = st.sidebar.selectbox(
    "Category",
    ["All"] + sorted(df["Category"].unique().tolist())
)

region = st.sidebar.selectbox(
    "Region",
    ["All"] + sorted(df["Region"].unique().tolist())
)

segment = st.sidebar.selectbox(
    "Segment",
    ["All"] + sorted(df["Segment"].unique().tolist())
)

st.sidebar.subheader("Sales Range")

min_sales = st.sidebar.number_input(
    "Minimum Sales",
    value=float(df["Sales"].min())
)

max_sales = st.sidebar.number_input(
    "Maximum Sales",
    value=float(df["Sales"].max())
)


# Apply Filters
filtered_df = df.copy()

if category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == category
    ]

if region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == region
    ]

if segment != "All":
    filtered_df = filtered_df[
        filtered_df["Segment"] == segment
    ]

filtered_df = filtered_df[
    (filtered_df["Sales"] >= min_sales) &
    (filtered_df["Sales"] <= max_sales)
]


# Summary Statistics
st.markdown("## Summary Statistics")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Total Sales",
        f"${filtered_df['Sales'].sum():,.0f}"
    )

with c2:
    st.metric(
        "Average Sales",
        f"${filtered_df['Sales'].mean():,.2f}"
    )

with c3:
    st.metric(
        "Highest Sale",
        f"${filtered_df['Sales'].max():,.2f}"
    )

with c4:
    st.metric(
        "Total Quantity",
        int(filtered_df["Quantity"].sum())
    )
st.divider()

# Filtered Data
st.subheader(" Filtered Sales Data")

st.dataframe(filtered_df, use_container_width=True)


# Download CSV
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    " Download Filtered CSV",
    csv,
    "filtered_sales.csv",
    "text/csv"
)


# Visualizations
st.divider()

st.markdown("## Sales Visualizations")

chart = st.selectbox(
    "Select Visualization",
    [
        "Average Sales by Category",
        "Sales Distribution by Region",
        "Sales Distribution",
        "Quantity vs Sales"
    ]
)

left, center, right = st.columns([1,2,1])

with center:

    if chart == "Average Sales by Category":

        avg_sales = filtered_df.groupby("Category")["Sales"].mean()

        fig, ax = plt.subplots(figsize=(6,4))

        ax.bar(
            avg_sales.index,
            avg_sales.values,
            color=["royalblue","orange","green"]
        )

        ax.set_xlabel("Category")
        ax.set_ylabel("Average Sales")
        ax.set_title("Average Sales by Category")

        st.pyplot(fig)

        st.write("### Information")
        st.write("Highest Category :", avg_sales.idxmax())
        st.write("Highest Average Sales :", round(avg_sales.max(),2))
        st.write("Lowest Average Sales :", round(avg_sales.min(),2))

    elif chart == "Sales Distribution by Region":

        region_sales = filtered_df.groupby("Region")["Sales"].sum()

        fig, ax = plt.subplots(figsize=(5,5))

        ax.pie(
            region_sales,
            labels=region_sales.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.axis("equal")

        st.pyplot(fig)

        st.write("### Information")
        st.write(region_sales)

    elif chart == "Sales Distribution":

        fig, ax = plt.subplots(figsize=(6,4))

        ax.hist(
            filtered_df["Sales"],
            bins=20,
            edgecolor="black"
        )

        ax.set_xlabel("Sales")
        ax.set_ylabel("Frequency")
        ax.set_title("Sales Distribution")

        st.pyplot(fig)

        st.write("### Information")
        st.write("Average Sales :", round(filtered_df["Sales"].mean(),2))
        st.write("Maximum Sales :", round(filtered_df["Sales"].max(),2))
        st.write("Minimum Sales :", round(filtered_df["Sales"].min(),2))

    elif chart == "Quantity vs Sales":

        fig, ax = plt.subplots(figsize=(6,4))

        ax.scatter(
            filtered_df["Quantity"],
            filtered_df["Sales"],
            alpha=0.7
        )

        ax.set_xlabel("Quantity")
        ax.set_ylabel("Sales")
        ax.set_title("Quantity vs Sales")

        st.pyplot(fig)

        st.write("### Information")
        st.write("Average Quantity :", round(filtered_df["Quantity"].mean(),2))
        st.write("Average Sales :", round(filtered_df["Sales"].mean(),2))
st.divider()

st.markdown(
"""
<div style="text-align:center;color:gray;">
Developed using Streamlit | Pandas | Matplotlib
</div>
""",
unsafe_allow_html=True
)