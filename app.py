
import streamlit as st
import pandas as pd
from pathlib import Path
from io import StringIO

from agents.supervisor import supervisor_agent


# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="FuturePulse AI",
    page_icon="🔮",
    layout="wide"
)


# -----------------------------------------
# CUSTOM DASHBOARD DESIGN
# -----------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0b1220;
    color: white;
}

h1, h2, h3, h4, p, label {
    color: white !important;
}

div[data-testid="stMetric"] {
    background-color: #17243a;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263b59;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px 22px;
}

div[data-testid="stExpander"] {
    background-color: #142136;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------------
# PROJECT HEADER
# -----------------------------------------

st.title("🔮 FuturePulse AI")

st.subheader(
    "AI Future Demand Predictor & Opportunity Creator"
)

st.write(
    "Predict tomorrow's demand. "
    "Discover today's business opportunities."
)

st.caption(
    "An intelligent multi-agent business intelligence platform"
)

st.divider()


# -----------------------------------------
# PROJECT OVERVIEW
# -----------------------------------------

st.header("📊 Project Overview")

col1, col2, col3 = st.columns(3)

col1.metric("AI Specialist Agents", "6")
col2.metric("ML Algorithm", "Linear Regression")
col3.metric("Supported Industries", "5")

st.divider()


# -----------------------------------------
# BUSINESS INPUT SECTION
# -----------------------------------------

st.header("🏢 Business Analysis")

left, right = st.columns(2)

with left:

    industry = st.selectbox(
        "Select Industry",
        [
            "Food and Beverages",
            "Agriculture",
            "Education",
            "Healthcare",
            "Retail"
        ]
    )

    location = st.text_input(
        "Enter Location",
        "Andhra Pradesh, India"
    )


with right:

    audience = st.text_input(
        "Target Audience",
        "College Students"
    )

    budget = st.selectbox(
        "Available Budget",
        [
            "Low budget",
            "Medium budget",
            "High budget"
        ]
    )


st.divider()


# -----------------------------------------
# AI AGENT WORKFORCE
# -----------------------------------------

st.header("🤖 AI Workforce")

agent_names = [
    "Market Research Agent",
    "Data Analyst Agent",
    "Demand Prediction Agent",
    "Opportunity Finder Agent",
    "Business Validation Agent",
    "Report Generator Agent"
]

agent_columns = st.columns(2)

for i, name in enumerate(agent_names):

    with agent_columns[i % 2]:

        st.write("⚪ " + name)


st.divider()


# -----------------------------------------
# RUN THE COMPLETE AI WORKFLOW
# -----------------------------------------

if st.button(
    "🚀 Generate Business Opportunities",
    use_container_width=True
):

    if not location.strip() or not audience.strip():

        st.warning(
            "Please enter both location and target audience."
        )

    else:

        try:

            with st.spinner(
                "FuturePulse AI agents are analyzing your market..."
            ):

                results = supervisor_agent(
                    industry,
                    location,
                    audience,
                    budget
                )

            st.success(
                "All six agents completed their analysis!"
            )

            st.balloons()

            st.divider()


            # -----------------------------------------
            # MARKET RESEARCH RESULTS
            # -----------------------------------------

            st.header("🔍 Market Research")

            with st.expander(
                "View Market Research Report",
                expanded=True
            ):

                st.write(results["market_report"])


            # -----------------------------------------
            # DATA ANALYSIS RESULTS
            # -----------------------------------------

            st.header("📊 Data Analysis")

            with st.expander(
                "View Sales Analysis",
                expanded=True
            ):

                st.write(results["data_report"])

                st.info(
                    "The current demonstration dataset contains "
                    "sample sales records."
                )


            # -----------------------------------------
            # DEMAND PREDICTION RESULTS
            # -----------------------------------------

            st.header("🔮 Future Demand Prediction")

            with st.expander(
                "View Demand Forecast",
                expanded=True
            ):

                st.write(results["forecast"])

                # Read the forecast returned by the supervisor
                forecast_df = pd.read_csv(
                    StringIO(results["forecast"]),
                    sep=r"\s+",
                    engine="python"
                )

                forecast_df["Date"] = pd.to_datetime(
                    forecast_df["Date"]
                )

                forecast_df["Predicted_Sales"] = pd.to_numeric(
                    forecast_df["Predicted_Sales"]
                )

                st.subheader("Future Demand Forecast Chart")

                st.line_chart(
                    forecast_df.set_index("Date")[
                        ["Predicted_Sales"]
                    ]
                )

                st.caption(
                    "Predictions are estimates from a simple "
                    "Linear Regression model."
                )


            # -----------------------------------------
            # HISTORICAL SALES VS FORECAST
            # -----------------------------------------

            st.header("📈 Historical Sales vs Predicted Demand")

            root = Path(__file__).resolve().parent

            sales_file = root / "data" / "sales.csv"

            historical_df = pd.read_csv(sales_file)

            historical_df["Date"] = pd.to_datetime(
                historical_df["Date"]
            )

            historical_df = (
                historical_df.groupby("Date")["Sales"]
                .sum()
                .reset_index()
            )

            historical_df = historical_df.rename(
                columns={"Sales": "Actual Sales"}
            )

            future_df = forecast_df.rename(
                columns={
                    "Predicted_Sales": "Predicted Sales"
                }
            )

            historical_df["Predicted Sales"] = float("nan")

            future_df["Actual Sales"] = float("nan")

            combined_df = pd.concat(
                [
                    historical_df,
                    future_df[
                        ["Date", "Actual Sales", "Predicted Sales"]
                    ]
                ],
                ignore_index=True
            )

            combined_df = combined_df.set_index("Date")

            st.line_chart(
                combined_df[
                    ["Actual Sales", "Predicted Sales"]
                ]
            )


            # -----------------------------------------
            # BUSINESS OPPORTUNITIES
            # -----------------------------------------

            st.header("💡 Business Opportunities")

            with st.expander(
                "View Identified Business Opportunities",
                expanded=True
            ):

                st.write(results["opportunities"])


            # -----------------------------------------
            # BUSINESS VALIDATION
            # -----------------------------------------

            st.header("✅ Business Validation")

            with st.expander(
                "View Feasibility and Risk Analysis",
                expanded=True
            ):

                st.write(results["validation"])


            # -----------------------------------------
            # PDF REPORT DOWNLOAD
            # -----------------------------------------

            st.divider()

            st.header("📄 Download Business Report")

            report_path = Path(
                results["report_path"]
            )

            if report_path.exists():

                with open(report_path, "rb") as file:

                    st.download_button(
                        label="⬇️ Download FuturePulse AI Report",

                        data=file,

                        file_name="FuturePulse_AI_Report.pdf",

                        mime="application/pdf",

                        use_container_width=True
                    )

            else:

                st.warning(
                    "The PDF report could not be found."
                )


        except Exception as e:

            st.error(
                f"An error occurred: {str(e)}"
            )


# -----------------------------------------
# FOOTER
# -----------------------------------------

st.divider()

st.markdown(
    "### 🔮 FuturePulse AI"
)

st.caption(
    "Intelligent Multi-Agent Business Intelligence System"
)

st.caption(
    "Predict Tomorrow. Discover Today's Opportunities."
)
