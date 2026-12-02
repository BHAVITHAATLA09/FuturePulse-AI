
from pathlib import Path

from agents.market_research import market_research_agent
from agents.data_analyst import data_analyst_agent
from agents.demand_predictor import demand_prediction_agent
from agents.opportunity_finder import opportunity_finder_agent
from agents.business_validator import business_validation_agent
from agents.report_generator import report_generator_agent


def supervisor_agent(industry, location, audience, budget):

    print("\n====================================")
    print("       FUTUREPULSE AI WORKFORCE")
    print("====================================")

    root = Path(__file__).resolve().parent.parent
    data_file = root / "data" / "sales.csv"

    # AGENT 1: Market Research
    print("\n[1/6] Market Research Agent working...")

    market_report = market_research_agent(
        industry, location, audience
    )

    print("Market research completed!")

    # AGENT 2: Data Analysis
    print("\n[2/6] Data Analyst Agent working...")

    df = data_analyst_agent(data_file)
    data_report = df.to_string(index=False)

    print("Data analysis completed!")

    # AGENT 3: Demand Prediction
    print("\n[3/6] Demand Prediction Agent working...")

    forecast = demand_prediction_agent(data_file)
    forecast_report = forecast.to_string(index=False)

    print("Demand prediction completed!")

    # AGENT 4: Opportunity Finder
    print("\n[4/6] Opportunity Finder Agent working...")

    opportunities = opportunity_finder_agent(
        industry,
        location,
        audience,
        market_report,
        forecast_report
    )

    print("Opportunities identified!")

    # AGENT 5: Business Validation
    print("\n[5/6] Business Validation Agent working...")

    validation = business_validation_agent(
        opportunities,
        location,
        budget
    )

    print("Business validation completed!")

    # AGENT 6: Report Generator
    print("\n[6/6] Report Generator Agent working...")

    report_path = report_generator_agent(
        market_report,
        data_report,
        forecast_report,
        opportunities,
        validation
    )

    print("\n====================================")
    print(" FUTUREPULSE AI WORKFLOW COMPLETED!")
    print("====================================")

    # Return results to the Streamlit dashboard
    return {
        "market_report": market_report,
        "data_report": data_report,
        "forecast": forecast_report,
        "opportunities": opportunities,
        "validation": validation,
        "report_path": report_path
    }


if __name__ == "__main__":

    supervisor_agent(
        industry="Food and Beverages",
        location="Andhra Pradesh, India",
        audience="College Students",
        budget="Low budget"
    )
