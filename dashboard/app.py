import os
import requests
import pandas as pd
import streamlit as st
import plotly.express as px

# ============================================================
# CONFIGURATION
# ============================================================

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:8000"
)

st.set_page_config(
    page_title="Credit Risk Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# FUTURISTIC DARK THEME
# ============================================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(ellipse at top left, #102b42 0%, transparent 40%),
            linear-gradient(135deg, #07111f 0%, #0b1728 55%, #07111f 100%);
        color: #e5f0ff;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0b192b, #07111f);
        border-right: 1px solid #18364c;
    }

    .main-title {
        font-size: 36px;
        font-weight: 800;
        color: #e8f5ff;
        letter-spacing: -1px;
    }

    .subtitle {
        color: #8ba7bf;
        font-size: 14px;
        margin-bottom: 25px;
    }

    .section-title {
        color: #55d6ff;
        font-size: 19px;
        font-weight: 700;
        margin-top: 12px;
        margin-bottom: 15px;
    }

    .status-panel {
        background: rgba(18, 42, 62, 0.75);
        border: 1px solid #1c4962;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 15px;
    }

    .stMetric {
        background: linear-gradient(145deg, #10263a, #0c1b2b);
        border: 1px solid #1b4058;
        padding: 18px;
        border-radius: 12px;
    }

    [data-testid="stMetricValue"] {
        color: #55d6ff;
        font-weight: 800;
    }

    [data-testid="stMetricLabel"] {
        color: #a9c1d6;
    }

    div[data-testid="stForm"] {
        background: rgba(14, 33, 51, 0.75);
        border: 1px solid #1b4058;
        border-radius: 14px;
        padding: 20px;
    }

    .stButton > button,
    .stFormSubmitButton > button {
        background: linear-gradient(90deg, #087fa7, #12b8d8);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 700;
        min-height: 42px;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        background: linear-gradient(90deg, #0a9bc9, #39d7f5);
        color: white;
        border: none;
    }

    div[data-baseweb="input"] input,
    div[data-baseweb="select"] {
        background-color: #10263a;
    }

    .footer {
        color: #64829a;
        font-size: 12px;
        text-align: center;
        padding: 25px 0 10px 0;
    }

    hr {
        border-color: #1b4058;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# API HELPERS
# ============================================================

@st.cache_data(ttl=60)
def get_api_data(endpoint: str):
    response = requests.get(
        f"{API_BASE_URL}{endpoint}",
        timeout=10
    )

    response.raise_for_status()

    return response.json()

def check_api_health():
    try:
        response = requests.get(
            f"{API_BASE_URL}/health",
            timeout=5
        )

        return response.status_code == 200

    except requests.RequestException:
        return False

def display_error(message):
    st.error(message)

# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## ◈ CREDIT INTELLIGENCE")

    st.caption("FINANCIAL RISK MONITORING SYSTEM")

    st.divider()

    st.markdown("### SYSTEM STATUS")

    if check_api_health():
        st.success("API ONLINE")
        st.caption("Database connection available")
    else:
        st.error("API OFFLINE")
        st.caption("Start FastAPI to load live analytics")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Portfolio Overview",
            "Risk Segmentation",
            "Customer Prediction"
        ]
    )

    st.divider()

    if st.button("↻ Refresh Dashboard", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.markdown("### DATA SOURCE")

    st.caption(
        "UCI Default of Credit Card Clients"
    )

    st.caption("Observation period: April–September 2005")

    st.caption("Currency: New Taiwan Dollars (NTD)")

    st.divider()

    st.caption("CREDIT RISK INTELLIGENCE")
    st.caption("Portfolio Analytics | ML | Explainability")

# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">CREDIT RISK INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Advanced Portfolio Monitoring & Default Risk Analytics'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ============================================================
# PORTFOLIO OVERVIEW
# ============================================================

if page == "Portfolio Overview":

    st.markdown(
        '<div class="section-title">◈ PORTFOLIO OVERVIEW</div>',
        unsafe_allow_html=True
    )

    try:
        data = get_api_data("/portfolio/summary")

        metrics = data["portfolio_metrics"]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "TOTAL CUSTOMERS",
                f'{int(metrics["total_customers"]):,}'
            )

        with col2:
            st.metric(
                "DEFAULT RATE",
                f'{float(metrics["default_rate"]):.2f}%'
            )

        with col3:
            st.metric(
                "DEFAULTED CUSTOMERS",
                f'{int(metrics["defaulted_customers"]):,}'
            )

        col4, col5 = st.columns(2)

        with col4:
            st.metric(
                "TOTAL CREDIT LIMIT",
                f'NTD {float(metrics["total_credit_limit"]):,.0f}'
            )

        with col5:
            st.metric(
                "NET SEPTEMBER STATEMENT BALANCE",
                f'NTD {float(metrics["total_outstanding_balance"]):,.0f}'
            )

        st.divider()

        st.markdown(
            '<div class="section-title">PORTFOLIO INSIGHTS</div>',
            unsafe_allow_html=True
        )

        defaulted = int(metrics["defaulted_customers"])
        total = int(metrics["total_customers"])

        non_defaulted = total - defaulted

        portfolio_df = pd.DataFrame({
            "Customer Status": [
                "Defaulted",
                "Non-defaulted"
            ],
            "Customers": [
                defaulted,
                non_defaulted
            ]
        })

        col1, col2 = st.columns(2)

        with col1:

            fig = px.pie(
                portfolio_df,
                names="Customer Status",
                values="Customers",
                hole=0.65,
                title="CUSTOMER DISTRIBUTION",
                color="Customer Status",
                color_discrete_map={
                    "Defaulted": "#ff5b78",
                    "Non-defaulted": "#20c997"
                }
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                legend_title_text=""
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:

            fig = px.bar(
                portfolio_df,
                x="Customer Status",
                y="Customers",
                color="Customer Status",
                text="Customers",
                color_discrete_map={
                    "Defaulted": "#ff5b78",
                    "Non-defaulted": "#20c997"
                },
                title="CUSTOMER COUNT BY STATUS"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                showlegend=False
            )

            st.plotly_chart(fig, use_container_width=True)

        st.info(
            "Historical portfolio statistics from the 2005 UCI dataset. "
            "Statement balance is not equivalent to exposure at default (EAD)."
        )

    except (requests.RequestException, KeyError, ValueError, TypeError) as error:
        display_error(
            f"Unable to load portfolio overview: {error}"
        )

# ============================================================
# RISK SEGMENTATION
# ============================================================

elif page == "Risk Segmentation":

    st.markdown(
        '<div class="section-title">◈ RISK SEGMENTATION ANALYTICS</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Explore historical default patterns across repayment and "
        "credit-utilization segments."
    )

    # --------------------------------------------------------
    # REPAYMENT STATUS
    # --------------------------------------------------------

    st.markdown("### 01 | SEPTEMBER REPAYMENT STATUS")

    try:
        data = get_api_data(
            "/portfolio/default-rate-by-delay"
        )

        df = pd.DataFrame(data["segments"])

        fig = px.bar(
            df,
            x="pay_0",
            y="default_rate",
            text="default_rate",
            color="default_rate",
            color_continuous_scale="Turbo",
            title="DEFAULT RATE BY PAY_0"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_title="September Repayment Status",
            yaxis_title="Default Rate (%)"
        )

        st.plotly_chart(fig, use_container_width=True)

    except (requests.RequestException, KeyError, ValueError, TypeError) as error:
        display_error(f"Unable to load repayment analysis: {error}")

    st.divider()

    # --------------------------------------------------------
    # DELAY COUNT
    # --------------------------------------------------------

    st.markdown("### 02 | NUMBER OF DELAYED-PAYMENT MONTHS")

    try:
        data = get_api_data(
            "/portfolio/default-rate-by-delay-count"
        )

        df = pd.DataFrame(data["segments"])

        fig = px.line(
            df,
            x="delay_months_count",
            y="default_rate",
            markers=True,
            text="default_rate",
            title="DEFAULT RATE VS DELAY FREQUENCY"
        )

        fig.update_traces(
            line=dict(color="#22c8ff", width=3),
            marker=dict(size=10)
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_title="Number of Delayed-Payment Months",
            yaxis_title="Default Rate (%)"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    except (requests.RequestException, KeyError, ValueError, TypeError) as error:
        display_error(f"Unable to load delay-count analysis: {error}")

    st.divider()

    # --------------------------------------------------------
    # UTILIZATION
    # --------------------------------------------------------

    st.markdown("### 03 | CREDIT UTILIZATION")

    try:
        data = get_api_data(
            "/portfolio/default-rate-by-utilization"
        )

        df = pd.DataFrame(data["segments"])

        order = [
            "Negative",
            "0-30%",
            "30-60%",
            "60-100%",
            ">100%"
        ]

        df["utilization_group"] = pd.Categorical(
            df["utilization_group"],
            categories=order,
            ordered=True
        )

        df = df.sort_values("utilization_group")

        fig = px.bar(
            df,
            x="utilization_group",
            y="default_rate",
            text="default_rate",
            color="default_rate",
            color_continuous_scale="Plasma",
            title="DEFAULT RATE BY CREDIT UTILIZATION"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_title="September Statement Balance / Credit Limit",
            yaxis_title="Default Rate (%)"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    except (requests.RequestException, KeyError, ValueError, TypeError) as error:
        display_error(f"Unable to load utilization analysis: {error}")

# ============================================================
# CUSTOMER PREDICTION
# ============================================================

elif page == "Customer Prediction":

    st.markdown(
        '<div class="section-title">◈ CUSTOMER DEFAULT PREDICTION</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Enter customer financial information to estimate "
        "the calibrated probability of next-month default."
    )

    st.warning(
        "This is a historical-model demonstration using 2005 data. "
        "Risk categories are illustrative and are not lending decisions."
    )

    # --------------------------------------------------------
    # INPUT DEFINITIONS
    # --------------------------------------------------------

    input_fields = {
        "LIMIT_BAL": (200000.0, 1.0, None, 1000.0),
        "SEX": (2, 1, 2, 1),
        "EDUCATION": (2, 0, 6, 1),
        "MARRIAGE": (1, 0, 3, 1),
        "AGE": (30, 21, 79, 1),

        "PAY_0": (0, -2, 8, 1),
        "PAY_2": (0, -2, 8, 1),
        "PAY_3": (0, -2, 8, 1),
        "PAY_4": (0, -2, 8, 1),
        "PAY_5": (0, -2, 8, 1),
        "PAY_6": (0, -2, 8, 1),

        "BILL_AMT1": (50000.0, None, None, 1000.0),
        "BILL_AMT2": (45000.0, None, None, 1000.0),
        "BILL_AMT3": (40000.0, None, None, 1000.0),
        "BILL_AMT4": (35000.0, None, None, 1000.0),
        "BILL_AMT5": (30000.0, None, None, 1000.0),
        "BILL_AMT6": (25000.0, None, None, 1000.0),

        "PAY_AMT1": (5000.0, 0.0, None, 1000.0),
        "PAY_AMT2": (5000.0, 0.0, None, 1000.0),
        "PAY_AMT3": (5000.0, 0.0, None, 1000.0),
        "PAY_AMT4": (5000.0, 0.0, None, 1000.0),
        "PAY_AMT5": (5000.0, 0.0, None, 1000.0),
        "PAY_AMT6": (5000.0, 0.0, None, 1000.0),
    }

    # --------------------------------------------------------
    # PREDICTION FORM
    # --------------------------------------------------------

    with st.form("customer_prediction_form"):

        st.markdown("### CUSTOMER PROFILE")

        form_data = {}

        profile_fields = [
            "LIMIT_BAL",
            "SEX",
            "EDUCATION",
            "MARRIAGE",
            "AGE"
        ]

        col1, col2, col3 = st.columns(3)

        for index, field in enumerate(profile_fields):

            default, minimum, maximum, step = input_fields[field]

            column = [col1, col2, col3][index % 3]

            with column:

                form_data[field] = st.number_input(
                    field,
                    min_value=minimum,
                    max_value=maximum,
                    value=default,
                    step=step,
                    key=f"prediction_{field}"
                )

        st.divider()

        st.markdown("### REPAYMENT STATUS")

        payment_fields = [
            "PAY_0",
            "PAY_2",
            "PAY_3",
            "PAY_4",
            "PAY_5",
            "PAY_6"
        ]

        columns = st.columns(3)

        for index, field in enumerate(payment_fields):

            default, minimum, maximum, step = input_fields[field]

            with columns[index % 3]:

                form_data[field] = st.number_input(
                    field,
                    min_value=minimum,
                    max_value=maximum,
                    value=default,
                    step=step,
                    key=f"prediction_{field}"
                )

        st.divider()

        st.markdown("### BILL STATEMENTS (NTD)")

        bill_fields = [
            "BILL_AMT1",
            "BILL_AMT2",
            "BILL_AMT3",
            "BILL_AMT4",
            "BILL_AMT5",
            "BILL_AMT6"
        ]

        columns = st.columns(3)

        for index, field in enumerate(bill_fields):

            default, minimum, maximum, step = input_fields[field]

            with columns[index % 3]:

                form_data[field] = st.number_input(
                    field,
                    min_value=minimum,
                    max_value=maximum,
                    value=default,
                    step=step,
                    key=f"prediction_{field}"
                )

        st.divider()

        st.markdown("### PREVIOUS PAYMENTS (NTD)")

        payment_amount_fields = [
            "PAY_AMT1",
            "PAY_AMT2",
            "PAY_AMT3",
            "PAY_AMT4",
            "PAY_AMT5",
            "PAY_AMT6"
        ]

        columns = st.columns(3)

        for index, field in enumerate(payment_amount_fields):

            default, minimum, maximum, step = input_fields[field]

            with columns[index % 3]:

                form_data[field] = st.number_input(
                    field,
                    min_value=minimum,
                    max_value=maximum,
                    value=default,
                    step=step,
                    key=f"prediction_{field}"
                )

        st.divider()

        submitted = st.form_submit_button(
            "GENERATE DEFAULT RISK PREDICTION",
            use_container_width=True
        )

    # --------------------------------------------------------
    # PREDICTION RESULT
    # --------------------------------------------------------

    if submitted:

        try:
            response = requests.post(
                f"{API_BASE_URL}/predict",
                json=form_data,
                timeout=30
            )

            response.raise_for_status()

            result = response.json()

            probability = float(
                result["default_probability"]
            )

            risk_category = result["risk_category"]

            st.divider()

            st.markdown("### PREDICTION RESULT")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "CALIBRATED DEFAULT PROBABILITY",
                    f"{probability * 100:.2f}%"
                )

            with col2:

                st.metric(
                    "ILLUSTRATIVE RISK CATEGORY",
                    risk_category.upper()
                )

            st.progress(probability)

            if risk_category == "High":
                st.error(
                    "High illustrative risk band. "
                    "The model assigns a relatively high estimated "
                    "probability of next-month default."
                )

            elif risk_category == "Moderate":
                st.warning(
                    "Moderate illustrative risk band."
                )

            else:
                st.success(
                    "Low illustrative risk band."
                )

            st.caption(
                "This is a model estimate, not a guarantee of default "
                "or a recommendation to approve or reject credit."
            )

        except requests.HTTPError as error:

            try:
                detail = error.response.json().get(
                    "detail",
                    "Prediction API returned an error."
                )
            except ValueError:
                detail = "Prediction API returned an error."

            st.error(f"Prediction failed: {detail}")

        except requests.RequestException as error:

            st.error(
                f"Unable to connect to prediction API: {error}"
            )

        except (KeyError, ValueError, TypeError) as error:

            st.error(
                f"Unexpected prediction response: {error}"
            )

# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        CREDIT RISK INTELLIGENCE SYSTEM |
        HISTORICAL DATA ANALYTICS |
        MACHINE LEARNING & GENAI PORTFOLIO PROJECT
        <br><br>
        UCI Default of Credit Card Clients Dataset — 2005
    </div>
    """,
    unsafe_allow_html=True
)