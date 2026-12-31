from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Online Retail Data Cleaning Dashboard",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "Online Retail.xlsx"
CLEAN_FILE = BASE_DIR / "data" / "cleaned_sales.csv"


# ---------------------------------------------------------
# 2. WELCOME SECTION
# ---------------------------------------------------------

st.markdown("""
<div style="
    background: linear-gradient(120deg, #102A43, #247BA0);
    padding: 35px;
    border-radius: 15px;
    text-align: center;
">

<h4 style="color: #BFE3F2; letter-spacing: 3px;">
WELCOME TO MY PROJECT
</h4>

<h1 style="color: white;">
Online Retail Data Cleaning & Analytics
</h1>

<p style="color: #EAF6FA; font-size: 17px;">
Transforming Raw Data into Meaningful Insights
</p>

<p style="color: white;">
Python | Pandas | Streamlit | Plotly
</p>

</div>
""", unsafe_allow_html=True)

st.write("")


# ---------------------------------------------------------
# 3. LOAD DATASET
# ---------------------------------------------------------

@st.cache_data
def load_data(raw_path, clean_path):

    raw_df = (
        pd.read_excel(raw_path)
        if raw_path.exists()
        else None
    )

    clean_df = (
        pd.read_csv(clean_path)
        if clean_path.exists()
        else None
    )

    return raw_df, clean_df


raw_df, df = load_data(RAW_FILE, CLEAN_FILE)

if df is None:

    st.error(
        "Cleaned dataset not found. "
        "Please run your data_cleaning.py file first."
    )

    st.stop()

if raw_df is None:

    st.warning(
        "Raw Excel dataset not found. "
        "Some data quality metrics will not be available."
    )


# Convert columns into correct data types

if "invoicedate" in df.columns:

    df["invoicedate"] = pd.to_datetime(
        df["invoicedate"],
        errors="coerce"
    )


for col in ["quantity", "unitprice", "total_sales"]:

    if col in df.columns:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )


# ---------------------------------------------------------
# 4. SIDEBAR FILTERS
# ---------------------------------------------------------

st.sidebar.title("📊 Dashboard Filters")

filtered_df = df.copy()


# Country filter

if "country" in df.columns:

    country_list = sorted(
        df["country"].dropna().astype(str).unique()
    )

    selected_countries = st.sidebar.multiselect(
        "Select Country",
        country_list,
        default=country_list
    )

    if selected_countries:

        filtered_df = filtered_df[
            filtered_df["country"].astype(str).isin(
                selected_countries
            )
        ]

    else:

        filtered_df = filtered_df.iloc[0:0]


# Date filter

if "invoicedate" in filtered_df.columns:

    valid_dates = filtered_df["invoicedate"].dropna()

    if not valid_dates.empty:

        min_date = valid_dates.min().date()
        max_date = valid_dates.max().date()

        selected_dates = st.sidebar.date_input(
            "Select Invoice Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )

        if (
            isinstance(selected_dates, (tuple, list))
            and len(selected_dates) == 2
        ):

            start_date, end_date = selected_dates

            filtered_df = filtered_df[
                filtered_df["invoicedate"].dt.date.between(
                    start_date,
                    end_date
                )
            ]


# ---------------------------------------------------------
# 5. KEY PERFORMANCE INDICATORS
# ---------------------------------------------------------

total_rows = len(df)

filtered_rows = len(filtered_df)

total_sales = (
    filtered_df["total_sales"].sum()
    if "total_sales" in filtered_df.columns
    else 0
)

unique_customers = (
    filtered_df["customerid"].nunique()
    if "customerid" in filtered_df.columns
    else 0
)

raw_missing = (
    int(raw_df.isna().sum().sum())
    if raw_df is not None
    else None
)

raw_duplicates = (
    int(raw_df.duplicated().sum())
    if raw_df is not None
    else None
)

st.header("📌 Key Performance Indicators")

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "Cleaned Records",
    f"{total_rows:,}"
)

k2.metric(
    "Filtered Records",
    f"{filtered_rows:,}"
)

k3.metric(
    "Net Sales",
    f"£{total_sales:,.2f}"
)

k4.metric(
    "Unique Customers",
    f"{unique_customers:,}"
)


# ---------------------------------------------------------
# 6. DATA QUALITY ANALYSIS
# ---------------------------------------------------------

st.divider()

st.header("1. Data Quality Analysis")

q1, q2, q3 = st.columns(3)

q1.metric(
    "Raw Missing Cells",
    f"{raw_missing:,}"
    if raw_missing is not None
    else "N/A"
)

q2.metric(
    "Raw Duplicate Rows",
    f"{raw_duplicates:,}"
    if raw_duplicates is not None
    else "N/A"
)

q3.metric(
    "Rows After Cleaning",
    f"{len(df):,}"
)


left, right = st.columns(2)


# Missing values graph

with left:

    if raw_df is not None:

        missing_values = raw_df.isna().sum()

        missing_values = missing_values[
            missing_values > 0
        ].sort_values()

        if not missing_values.empty:

            missing_chart_df = (
                missing_values
                .rename_axis("Column")
                .reset_index(name="Missing Values")
            )

            fig = px.bar(
                missing_chart_df,
                x="Missing Values",
                y="Column",
                orientation="h",
                title="Missing Values by Column",
                text_auto=True,
                color="Missing Values",
                color_continuous_scale="Blues"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.success("No missing values found.")

    else:

        st.info("Raw dataset unavailable.")


# Dataset completeness pie chart

with right:

    if raw_df is not None:

        present_cells = int(
            raw_df.size - raw_df.isna().sum().sum()
        )

        missing_cells = int(
            raw_df.isna().sum().sum()
        )

        fig = px.pie(
            names=["Present Cells", "Missing Cells"],
            values=[present_cells, missing_cells],
            hole=0.5,
            title="Dataset Completeness"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ---------------------------------------------------------
# 7. SALES AND PRODUCT ANALYSIS
# ---------------------------------------------------------

st.divider()

st.header("2. Sales & Product Analysis")

col1, col2 = st.columns(2)


# Top 10 products

with col1:

    if {"description", "quantity"}.issubset(
        filtered_df.columns
    ):

        top_products = (
            filtered_df
            .groupby("description", dropna=False)["quantity"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .sort_values()
            .reset_index()
        )

        fig = px.bar(
            top_products,
            x="quantity",
            y="description",
            orientation="h",
            title="Top 10 Products by Net Quantity Sold",
            labels={
                "quantity": "Net Quantity",
                "description": "Product"
            },
            text_auto=".2s",
            color="quantity",
            color_continuous_scale="Blues"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# Monthly sales trend

with col2:

    if {"invoicedate", "total_sales"}.issubset(
        filtered_df.columns
    ):

        monthly_data = filtered_df.dropna(
            subset=["invoicedate"]
        ).copy()

        if not monthly_data.empty:

            monthly_data["Month"] = (
                monthly_data["invoicedate"]
                .dt.to_period("M")
                .astype(str)
            )

            monthly_sales = (
                monthly_data
                .groupby("Month", as_index=False)["total_sales"]
                .sum()
            )

            fig = px.line(
                monthly_sales,
                x="Month",
                y="total_sales",
                markers=True,
                title="Monthly Sales Trend",
                labels={
                    "total_sales": "Net Sales Revenue"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


col3, col4 = st.columns(2)


# Country sales

with col3:

    if {"country", "total_sales"}.issubset(
        filtered_df.columns
    ):

        country_sales = (
            filtered_df
            .groupby("country")["total_sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .sort_values()
            .reset_index()
        )

        fig = px.bar(
            country_sales,
            x="total_sales",
            y="country",
            orientation="h",
            title="Top 10 Countries by Net Sales",
            labels={
                "total_sales": "Net Sales",
                "country": "Country"
            },
            text_auto=".2s",
            color="total_sales",
            color_continuous_scale="Teal"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# Quantity distribution

with col4:

    if "quantity" in filtered_df.columns:

        positive_quantity = filtered_df.loc[
            filtered_df["quantity"] > 0,
            "quantity"
        ].dropna()

        fig = px.histogram(
            positive_quantity,
            x="quantity",
            nbins=50,
            title="Distribution of Product Quantity",
            labels={
                "quantity": "Quantity"
            },
            color_discrete_sequence=["#247BA0"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ---------------------------------------------------------
# 8. OUTLIER AND CORRELATION ANALYSIS
# ---------------------------------------------------------

st.divider()

st.header("3. Price & Relationship Analysis")

left, right = st.columns(2)


# Outlier detection

with left:

    if "unitprice" in filtered_df.columns:

        fig = px.box(
            filtered_df,
            x="unitprice",
            title="Unit Price – Outlier Detection",
            labels={
                "unitprice": "Unit Price"
            },
            color_discrete_sequence=["#247BA0"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# Correlation heatmap

with right:

    numeric_columns = [
        col
        for col in [
            "quantity",
            "unitprice",
            "total_sales"
        ]
        if col in filtered_df.columns
    ]

    if len(numeric_columns) >= 2:

        correlation = filtered_df[
            numeric_columns
        ].corr(numeric_only=True)

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Correlation Heatmap"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ---------------------------------------------------------
# 9. CLEANED DATASET PREVIEW
# ---------------------------------------------------------

st.divider()

st.header("4. Cleaned Dataset")

with st.expander("View Cleaned Data Preview"):

    st.dataframe(
        filtered_df.head(100),
        use_container_width=True
    )


# Download cleaned dataset

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Cleaned Data (CSV)",
    data=csv_data,
    file_name="cleaned_sales_filtered.csv",
    mime="text/csv"
)


st.caption(
    "Note: The dashboard reads your existing "
    "data/cleaned_sales.csv. "
    "It does not modify your original Excel file "
    "or cleaning script."
)


# ---------------------------------------------------------
# 10. THANK YOU SECTION
# ---------------------------------------------------------

st.divider()

st.markdown("""
<div style="
    background: linear-gradient(120deg, #102A43, #247BA0);
    padding: 35px;
    border-radius: 15px;
    text-align: center;
">

<h1 style="color: white;">
Thank You!
</h1>

<p style="color: #EAF6FA; font-size: 17px;">
Thank you for exploring my Data Cleaning & Analytics Project.
</p>

<h4 style="color: #BFE3F2;">
Data Cleaning • Data Analysis • Data Visualization
</h4>

<p style="color: white;">
Hope you found the insights useful!
</p>

</div>
""", unsafe_allow_html=True)