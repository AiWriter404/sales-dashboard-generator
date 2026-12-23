import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sales Dashboard Generator", layout="wide")
st.title("📊 Sales Dashboard Generator")
st.write("Upload your sales CSV and get an instant dashboard.")

st.info("Your CSV should have these columns: Date, Product, Category, Region, Quantity, Price")

uploaded_file = st.file_uploader("Upload Sales CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    st.subheader("Sample Dashboard")
    st.write("No file uploaded yet, so here is a sample dashboard.")
    data = {
        "Date": ["2026-01-05", "2026-01-12", "2026-02-03", "2026-02-18", "2026-03-02", "2026-03-15", "2026-03-20", "2026-03-25"],
        "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Laptop", "Headphones", "Mouse", "Monitor"],
        "Category": ["Electronics", "Accessories", "Accessories", "Electronics", "Electronics", "Accessories", "Accessories", "Electronics"],
        "Region": ["Punjab", "Sindh", "Punjab", "KPK", "Sindh", "Punjab", "KPK", "Punjab"],
        "Quantity": [2, 10, 5, 3, 1, 8, 12, 2],
        "Price": [150000, 2500, 6000, 45000, 150000, 8000, 2500, 45000],
    }
    df = pd.DataFrame(data)

required_columns = ["Date", "Product", "Category", "Region", "Quantity", "Price"]
missing = [col for col in required_columns if col not in df.columns]

if missing:
    st.error("Missing columns: " + ", ".join(missing))
else:
    df["Date"] = pd.to_datetime(df["Date"])
    df["Sales"] = df["Quantity"] * df["Price"]
    total_sales = df["Sales"].sum()
    total_orders = len(df)
    avg_order = df["Sales"].mean()
    top_product = df.groupby("Product")["Sales"].sum().idxmax()
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Sales", "PKR " + format(total_sales, ",.0f"))
    col2.metric("Total Orders", total_orders)
    col3.metric("Average Order", "PKR " + format(avg_order, ",.0f"))
    col4.metric("Top Product", top_product)
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Sales by Category")
        st.bar_chart(df.groupby("Category")["Sales"].sum())
    with col2:
        st.subheader("Sales by Region")
        st.bar_chart(df.groupby("Region")["Sales"].sum())
    st.subheader("Monthly Sales Trend")
    monthly = df.set_index("Date").resample("ME")["Sales"].sum()
    st.line_chart(monthly)
    st.subheader("Top Products")
    top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).reset_index()
    st.dataframe(top_products, use_container_width=True)
    st.subheader("Sales Data")
    st.dataframe(df, use_container_width=True)
    csv = top_products.to_csv(index=False).encode("utf-8")
    st.download_button("Download Top Products CSV", csv, "top_products.csv", "text/csv")
