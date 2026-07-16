import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px
import os
from dotenv import load_dotenv
from config.logger import get_logger

logger = get_logger(__name__)

load_dotenv()

logger.info("Dashboard startup")

st.set_page_config(
    page_title="Marketing Campaign Analyzer",
    layout="wide",
    initial_sidebar_state="expanded"
)

COLORS = ["#6366f1", "#8b5cf6", "#a78bfa", "#c4b5fd", "#818cf8", "#4f46e5", "#7c3aed", "#5b21b6"]

@st.cache_resource
def init_connection():
    db_uri = os.getenv("DB_URI", "postgresql://postgres:postgres@localhost:5432/postgres")
    try:
        engine = create_engine(db_uri)
        return engine
    except Exception as e:
        logger.error(f"Unexpected exceptions during database connection: {e}")
        raise e

@st.cache_data
def load_data() -> pd.DataFrame:
    try:
        df = pd.read_sql("SELECT * FROM marketing_campaigns", init_connection())
        df["Date"] = pd.to_datetime(df["Date"])
        return df
    except Exception as e:
        logger.error(f"Unexpected exceptions during data loading: {e}")
        raise e

try:
    df = load_data()
except Exception as e:
    st.error(f"Database connection failed. Run `python run_pipeline.py` first.\n\n{e}")
    st.stop()

def apply_filters(df: pd.DataFrame) -> pd.DataFrame:
    st.sidebar.header("Filters")

    companies = st.sidebar.multiselect("Company", sorted(df["Company"].unique()))
    types = st.sidebar.multiselect("Campaign Type", sorted(df["Campaign_Type"].unique()))
    channels = st.sidebar.multiselect("Channel", sorted(df["Channel_Used"].unique()))
    locations = st.sidebar.multiselect("Location", sorted(df["Location"].unique()))

    date_min, date_max = df["Date"].min().date(), df["Date"].max().date()
    start, end = st.sidebar.date_input("Date Range", [date_min, date_max])

    filtered = df.copy()
    if companies:
        filtered = filtered[filtered["Company"].isin(companies)]
    if types:
        filtered = filtered[filtered["Campaign_Type"].isin(types)]
    if channels:
        filtered = filtered[filtered["Channel_Used"].isin(channels)]
    if locations:
        filtered = filtered[filtered["Location"].isin(locations)]

    filtered = filtered[
        (filtered["Date"] >= pd.to_datetime(start)) &
        (filtered["Date"] <= pd.to_datetime(end))
    ]
    return filtered

def render_kpis(df: pd.DataFrame) -> None:
    k1, k2, k3, k4, k5, k6 = st.columns(6)
    k1.metric("Campaigns", f"{len(df):,}")
    k2.metric("Clicks", f"{df['Clicks'].sum():,}")
    k3.metric("Impressions", f"{df['Impressions'].sum():,}")
    k4.metric("Avg ROI", f"{df['ROI'].mean():.2f}")
    k5.metric("Avg Conv Rate", f"{df['Conversion_Rate'].mean():.2%}")
    k6.metric("Avg Acq Cost", f"${df['Acquisition_Cost'].mean():,.2f}")

def render_charts(df: pd.DataFrame) -> None:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Clicks by Channel")
        data = df.groupby("Channel_Used")["Clicks"].sum().reset_index()
        fig = px.bar(data, x="Channel_Used", y="Clicks", color="Channel_Used", color_discrete_sequence=COLORS)
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Campaign Type Distribution")
        data = df["Campaign_Type"].value_counts().reset_index()
        fig = px.pie(data, names="Campaign_Type", values="count", color_discrete_sequence=COLORS, hole=0.4)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Location-wise ROI")
        data = df.groupby("Location")["ROI"].mean().reset_index().sort_values("ROI", ascending=True)
        fig = px.bar(data, x="ROI", y="Location", orientation="h", color="ROI", color_continuous_scale="Viridis")
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Engagement Score Distribution")
        fig = px.histogram(df, x="Engagement_Score", nbins=30, color_discrete_sequence=["#6366f1"])
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Top 10 Companies by ROI")
        data = df.groupby("Company")["ROI"].mean().reset_index().nlargest(10, "ROI")
        fig = px.bar(data, x="ROI", y="Company", orientation="h", color="ROI", color_continuous_scale="Viridis")
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Customer Segment Distribution")
        data = df["Customer_Segment"].value_counts().reset_index()
        fig = px.pie(data, names="Customer_Segment", values="count", color_discrete_sequence=COLORS, hole=0.4)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Monthly Performance")
        monthly = df.groupby(df["Date"].dt.to_period("M")).agg(
            Clicks=("Clicks", "sum"), Conversions=("Conversions", "sum")
        ).reset_index()
        monthly["Date"] = monthly["Date"].dt.to_timestamp()
        fig = px.line(monthly, x="Date", y=["Clicks", "Conversions"], markers=True, color_discrete_sequence=COLORS)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Language Distribution")
        data = df["Language"].value_counts().reset_index()
        fig = px.pie(data, names="Language", values="count", color_discrete_sequence=COLORS, hole=0.4)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    col3, col4 = st.columns(2)

    with col3:
        st.subheader("Cost vs ROI")
        fig = px.scatter(
            df, x="Acquisition_Cost", y="ROI", color="Campaign_Type",
            hover_data=["Company", "Campaign_ID"], opacity=0.6, color_discrete_sequence=COLORS
        )
        st.plotly_chart(fig, use_container_width=True)

    with col4:
        st.subheader("Top 10 Campaigns by Conversions")
        top = df.nlargest(10, "Conversions")[["Campaign_ID", "Company", "Conversions"]]
        fig = px.bar(top, x="Campaign_ID", y="Conversions", color="Company", text="Conversions", color_discrete_sequence=COLORS)
        fig.update_traces(textposition="outside")
        st.plotly_chart(fig, use_container_width=True)

filtered_df = apply_filters(df)

st.title("Marketing Campaign Performance Analyzer")
st.caption(f"Showing {len(filtered_df):,} of {len(df):,} campaigns")

render_kpis(filtered_df)
st.markdown("---")
render_charts(filtered_df)
