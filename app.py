# =====================================================
# NEXUS ANALYTICS AI
# FULL WORKING ENTERPRISE VERSION
# =====================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import PyPDF2

from sklearn.linear_model import LinearRegression
from openai import OpenAI

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Nexus Analytics AI",
    page_icon="🚀",
    layout="wide"
)

# =====================================================
# OPENAI
# =====================================================

OPENAI_API_KEY = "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"

client = OpenAI(
    api_key=OPENAI_API_KEY
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background:
    linear-gradient(
        135deg,
        #F8FAFC,
        #EEF2FF
    );
}

[data-testid="metric-container"] {

    background: white;

    border: 1px solid #E2E8F0;

    padding: 20px;

    border-radius: 18px;

    box-shadow:
    0 4px 18px rgba(0,0,0,0.05);
}

[data-testid="stSidebar"] {

    background: white;
}

.stButton > button {

    width: 100%;

    border: none;

    border-radius: 12px;

    padding: 12px;

    background:
    linear-gradient(
        135deg,
        #2563EB,
        #7C3AED
    );

    color: white;

    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# SESSION
# =====================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# =====================================================
# LOGIN PAGE
# =====================================================

if not st.session_state.logged_in:

    st.markdown("""
    <div style='text-align:center;padding-top:80px;'>

    <h1 style='font-size:72px;'>
    🚀 Nexus AI
    </h1>

    <p style='font-size:24px;color:gray;'>
    Enterprise Business Intelligence Platform
    </p>

    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1,2,1])

    with c2:

        st.subheader("Login")

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            if password == "admin123":

                st.session_state.logged_in = True
                st.rerun()

            else:

                st.error(
                    "Invalid credentials"
                )

# =====================================================
# MAIN APPLICATION
# =====================================================

else:

    # =================================================
    # SIDEBAR
    # =================================================

    st.sidebar.title("🚀 Nexus AI")

    uploaded_file = st.sidebar.file_uploader(
        "Upload CSV / Excel / PDF",
        type=["csv", "xlsx", "pdf"]
    )

    page = st.sidebar.radio(

        "Navigation",

        [

            "Executive Dashboard",

            "Sales Analytics",

            "Customer Insights",

            "Regional Analysis",

            "Forecasting",

            "Business Health",

            "Anomaly Detection",

            "Data Quality",

            "AI Auto Insights",

            "AI Assistant",

            "Exports"
        ]
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.rerun()

    # =================================================
    # NO FILE
    # =================================================

    if not uploaded_file:

        st.info(
            "Upload dataset to begin analytics."
        )

        st.stop()

    # =================================================
    # LOAD FILE
    # =================================================

    try:

        if uploaded_file.name.endswith(".csv"):

            df = pd.read_csv(
                uploaded_file
            )

        elif uploaded_file.name.endswith(".xlsx"):

            df = pd.read_excel(
                uploaded_file
            )

        elif uploaded_file.name.endswith(".pdf"):

            pdf_reader = PyPDF2.PdfReader(
                uploaded_file
            )

            pdf_text = ""

            for page_pdf in pdf_reader.pages:

                text = page_pdf.extract_text()

                if text:
                    pdf_text += text

            st.subheader("📄 PDF Analysis")

            st.text_area(
                "Extracted Content",
                pdf_text,
                height=500
            )

            st.stop()

    except Exception as e:

        st.error(f"File Error: {e}")

        st.stop()

    # =================================================
    # AUTO COLUMN DETECTION
    # =================================================

    sales_col = None
    profit_col = None
    customer_col = None
    region_col = None
    product_col = None
    date_col = None

    for col in df.columns:

        col_lower = col.lower()

        if (
            "sale" in col_lower
            or "revenue" in col_lower
            or "income" in col_lower
        ):

            sales_col = col

        if (
            "profit" in col_lower
            or "margin" in col_lower
        ):

            profit_col = col

        if (
            "customer" in col_lower
            or "client" in col_lower
            or "buyer" in col_lower
        ):

            customer_col = col

        if (
            "region" in col_lower
            or "city" in col_lower
            or "territory" in col_lower
        ):

            region_col = col

        if (
            "product" in col_lower
            or "item" in col_lower
            or "category" in col_lower
        ):

            product_col = col

        if (
            "date" in col_lower
            or "month" in col_lower
            or "year" in col_lower
            or "time" in col_lower
        ):

            date_col = col

    # =================================================
    # FILTERED DATAFRAME
    # =================================================

    filtered_df = df.copy()

    # =================================================
    # SMART DATE FILTERS
    # =================================================

    if date_col:

        try:

            filtered_df[date_col] = pd.to_datetime(
                filtered_df[date_col]
            )

            st.sidebar.markdown("---")

            st.sidebar.subheader(
                "📅 Date Filters"
            )

            quick_filter = st.sidebar.selectbox(

                "Quick Filters",

                [

                    "All Data",

                    "Last 7 Days",

                    "Last 30 Days",

                    "This Month",

                    "This Year",

                    "Q1",

                    "Q2",

                    "Q3",

                    "Q4"
                ]
            )

            current_date = filtered_df[
                date_col
            ].max()

            if quick_filter == "Last 7 Days":

                filtered_df = filtered_df[

                    filtered_df[date_col]
                    >=
                    (
                        current_date -
                        pd.Timedelta(days=7)
                    )
                ]

            elif quick_filter == "Last 30 Days":

                filtered_df = filtered_df[

                    filtered_df[date_col]
                    >=
                    (
                        current_date -
                        pd.Timedelta(days=30)
                    )
                ]

            elif quick_filter == "This Month":

                filtered_df = filtered_df[

                    filtered_df[date_col].dt.month
                    ==
                    current_date.month
                ]

            elif quick_filter == "This Year":

                filtered_df = filtered_df[

                    filtered_df[date_col].dt.year
                    ==
                    current_date.year
                ]

            elif quick_filter == "Q1":

                filtered_df = filtered_df[
                    filtered_df[date_col].dt.quarter == 1
                ]

            elif quick_filter == "Q2":

                filtered_df = filtered_df[
                    filtered_df[date_col].dt.quarter == 2
                ]

            elif quick_filter == "Q3":

                filtered_df = filtered_df[
                    filtered_df[date_col].dt.quarter == 3
                ]

            elif quick_filter == "Q4":

                filtered_df = filtered_df[
                    filtered_df[date_col].dt.quarter == 4
                ]

        except:
            pass

    # =================================================
    # KPIs
    # =================================================

    total_sales = 0
    total_profit = 0

    if sales_col:

        total_sales = int(
            filtered_df[sales_col].sum()
        )

    if profit_col:

        total_profit = int(
            filtered_df[profit_col].sum()
        )

    total_customers = len(filtered_df)

    growth = "18%"

    # =================================================
    # TOP INSIGHTS
    # =================================================

    top_product = "Unknown"
    top_region = "Unknown"
    top_customer = "Unknown"

    if product_col and sales_col:

        try:

            top_product = (

                filtered_df
                .groupby(product_col)[sales_col]
                .sum()
                .sort_values(ascending=False)
                .index[0]
            )

        except:
            pass

    if region_col and sales_col:

        try:

            top_region = (

                filtered_df
                .groupby(region_col)[sales_col]
                .sum()
                .sort_values(ascending=False)
                .index[0]
            )

        except:
            pass

    if customer_col and sales_col:

        try:

            top_customer = (

                filtered_df
                .groupby(customer_col)[sales_col]
                .sum()
                .sort_values(ascending=False)
                .index[0]
            )

        except:
            pass

    # =================================================
    # EXECUTIVE DASHBOARD
    # =================================================

    if page == "Executive Dashboard":

        st.title("🚀 Executive Dashboard")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Revenue",
            f"${total_sales:,}"
        )

        c2.metric(
            "Profit",
            f"${total_profit:,}"
        )

        c3.metric(
            "Records",
            total_customers
        )

        c4.metric(
            "Growth",
            growth
        )

        st.subheader("🧠 Executive Insights")

        i1, i2, i3 = st.columns(3)

        with i1:
            st.info(f"🏆 Top Product\n\n{top_product}")

        with i2:
            st.info(f"🌍 Top Region\n\n{top_region}")

        with i3:
            st.info(f"👑 Top Customer\n\n{top_customer}")

        st.subheader("Dataset Preview")

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

    # =================================================
    # SALES ANALYTICS
    # =================================================

    elif page == "Sales Analytics":

        st.title("📈 Sales Analytics")

        if date_col and sales_col:

            trend_df = (

                filtered_df
                .groupby(date_col)[sales_col]
                .sum()
                .reset_index()
            )

            fig = px.line(

                trend_df,

                x=date_col,

                y=sales_col,

                markers=True,

                template="plotly_white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if product_col and sales_col:

            st.subheader("📦 Top Products")

            top_products_df = (

                filtered_df
                .groupby(product_col)[sales_col]
                .sum()
                .sort_values(ascending=False)
                .head(10)
                .reset_index()
            )

            fig_products = px.bar(

                top_products_df,

                x=product_col,

                y=sales_col,

                color=sales_col,

                template="plotly_white"
            )

            st.plotly_chart(
                fig_products,
                use_container_width=True
            )

    # =================================================
    # CUSTOMER INSIGHTS
    # =================================================

    elif page == "Customer Insights":

        st.title("👥 Customer Insights")

        if customer_col and sales_col:

            customer_df = (

                filtered_df
                .groupby(customer_col)[sales_col]
                .sum()
                .sort_values(ascending=False)
                .head(10)
                .reset_index()
            )

            fig_customers = px.bar(

                customer_df,

                x=customer_col,

                y=sales_col,

                color=sales_col,

                template="plotly_white"
            )

            st.plotly_chart(
                fig_customers,
                use_container_width=True
            )

    # =================================================
    # REGIONAL ANALYSIS
    # =================================================

    elif page == "Regional Analysis":

        st.title("🌍 Regional Analysis")

        if region_col and sales_col:

            region_df = (

                filtered_df
                .groupby(region_col)[sales_col]
                .sum()
                .reset_index()
            )

            fig_region = px.pie(

                region_df,

                names=region_col,

                values=sales_col,

                hole=0.5,

                template="plotly_white"
            )

            st.plotly_chart(
                fig_region,
                use_container_width=True
            )

    # =================================================
    # FORECASTING
    # =================================================

    elif page == "Forecasting":

        st.title("🔮 Forecasting")

        try:

            trend_df = (

                filtered_df
                .groupby(date_col)[sales_col]
                .sum()
                .reset_index()
            )

            y = trend_df[sales_col].values

            X = np.arange(
                len(y)
            ).reshape(-1, 1)

            model = LinearRegression()

            model.fit(X, y)

            future_x = np.arange(

                len(y),

                len(y) + 5

            ).reshape(-1, 1)

            forecast_values = model.predict(
                future_x
            )

            forecast_df = pd.DataFrame({

                "Period": [
                    "Future 1",
                    "Future 2",
                    "Future 3",
                    "Future 4",
                    "Future 5"
                ],

                "Forecast": forecast_values
            })

            fig_forecast = px.line(

                forecast_df,

                x="Period",

                y="Forecast",

                markers=True,

                template="plotly_white"
            )

            st.plotly_chart(
                fig_forecast,
                use_container_width=True
            )

        except:

            st.warning(
                "Forecast unavailable."
            )

    # =================================================
    # BUSINESS HEALTH
    # =================================================

    elif page == "Business Health":

        st.title("🏥 Business Health")

        score = 0

        if total_sales > 50000:
            score += 40

        if total_profit > 10000:
            score += 30

        if total_customers > 50:
            score += 30

        if score > 100:
            score = 100

        st.metric(
            "Business Health Score",
            f"{score}/100"
        )

        st.progress(score / 100)

    # =================================================
    # ANOMALY DETECTION
    # =================================================

    elif page == "Anomaly Detection":

        st.title("🚨 Anomaly Detection")

        if sales_col:

            avg_sales = filtered_df[
                sales_col
            ].mean()

            anomalies = filtered_df[

                filtered_df[sales_col]
                >
                avg_sales * 2
            ]

            st.warning(
                f"Detected {len(anomalies)} anomalies."
            )

            st.dataframe(
                anomalies,
                use_container_width=True
            )

    # =================================================
    # DATA QUALITY
    # =================================================

    elif page == "Data Quality":

        st.title("🧹 Data Quality")

        duplicates = (
            filtered_df
            .duplicated()
            .sum()
        )

        missing_values = (
            filtered_df
            .isnull()
            .sum()
        )

        st.metric(
            "Duplicate Rows",
            duplicates
        )

        st.subheader("Missing Values")

        st.dataframe(
            missing_values
        )

    # =================================================
    # AI AUTO INSIGHTS
    # =================================================

    elif page == "AI Auto Insights":

        st.title("🧠 AI Auto Insights")

        if st.button(
            "Generate AI Insights"
        ):

            with st.spinner(
                "AI analyzing..."
            ):

                try:

                    dataset_preview = (

                        filtered_df
                        .head(30)
                        .to_string()
                    )

                    prompt = f"""
                    Analyze this business dataset.

                    Dataset:
                    {dataset_preview}

                    Revenue:
                    {total_sales}

                    Profit:
                    {total_profit}

                    Top Product:
                    {top_product}

                    Top Region:
                    {top_region}

                    Top Customer:
                    {top_customer}

                    Generate:
                    - executive summary
                    - risks
                    - opportunities
                    - recommendations
                    """

                    response = (
                        client.chat.completions.create(

                            model="gpt-4.1-mini",

                            messages=[

                                {
                                    "role": "system",

                                    "content": (
                                        "You are a professional "
                                        "business intelligence AI."
                                    )
                                },

                                {
                                    "role": "user",

                                    "content": prompt
                                }
                            ]
                        )
                    )

                    insights = (

                        response
                        .choices[0]
                        .message
                        .content
                    )

                    st.success(
                        "Insights generated."
                    )

                    st.markdown(insights)

                    st.download_button(

                        label="⬇️ Download Insights",

                        data=insights,

                        file_name="ai_insights.txt",

                        mime="text/plain"
                    )

                except Exception as e:

                    st.error(
                        f"AI Error: {e}"
                    )

    # =================================================
    # AI ASSISTANT
    # =================================================

    elif page == "AI Assistant":

        st.title("💬 AI Assistant")

        question = st.text_input(
            "Ask AI..."
        )

        if question:

            with st.spinner(
                "AI analyzing..."
            ):

                try:

                    dataset_preview = (

                        filtered_df
                        .head(20)
                        .to_string()
                    )

                    prompt = f"""
                    Analyze this business dataset.

                    Dataset:
                    {dataset_preview}

                    Question:
                    {question}
                    """

                    response = (
                        client.chat.completions.create(

                            model="gpt-4.1-mini",

                            messages=[

                                {
                                    "role": "system",

                                    "content": (
                                        "You are a business analyst AI."
                                    )
                                },

                                {
                                    "role": "user",

                                    "content": prompt
                                }
                            ]
                        )
                    )

                    answer = (

                        response
                        .choices[0]
                        .message
                        .content
                    )

                    st.success(answer)

                except Exception as e:

                    st.error(
                        f"AI Error: {e}"
                    )

    # =================================================
    # EXPORTS
    # =================================================

    elif page == "Exports":

        st.title("⬇️ Export Center")

        st.download_button(

            label="📄 Download Dataset CSV",

            data=filtered_df.to_csv(index=False),

            file_name="dataset.csv",

            mime="text/csv"
        )

        if product_col and sales_col:

            top_products_df = (

                filtered_df
                .groupby(product_col)[sales_col]
                .sum()
                .reset_index()
            )

            st.download_button(

                label="📦 Download Products CSV",

                data=top_products_df.to_csv(
                    index=False
                ),

                file_name="products.csv",

                mime="text/csv"
            )

        if customer_col and sales_col:

            customer_df = (

                filtered_df
                .groupby(customer_col)[sales_col]
                .sum()
                .reset_index()
            )

            st.download_button(

                label="👥 Download Customers CSV",

                data=customer_df.to_csv(
                    index=False
                ),

                file_name="customers.csv",

                mime="text/csv"
            )

