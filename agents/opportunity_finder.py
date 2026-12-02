
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def opportunity_finder_agent(industry, location, audience, market_report, forecast):

    prompt = f"""
    You are the Opportunity Finder Agent of FuturePulse AI.

    Industry: {industry}
    Location: {location}
    Target Audience: {audience}

    MARKET RESEARCH:
    {market_report}

    DEMAND FORECAST:
    {forecast}

    Identify 3 potential business opportunities.

    For each opportunity explain:
    1. Business idea
    2. Customer problem being solved
    3. Target customers
    4. Why demand may exist
    5. Approximate investment category (low, medium or high)
    6. Main challenges

    Use the supplied research and forecast as evidence.
    Do not invent market statistics or guarantee success.
    Clearly identify assumptions.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    sample_market_report = """
    College students may value affordable and convenient food.
    This is a hypothesis requiring local validation.
    """

    sample_forecast = """
    The demonstration model estimates an upward sales trend.
    The forecast is based on synthetic sample data.
    """

    result = opportunity_finder_agent(
        "Food and Beverages",
        "Andhra Pradesh, India",
        "College Students",
        sample_market_report,
        sample_forecast
    )

    print("\n FUTUREPULSE AI - BUSINESS OPPORTUNITIES\n")
    print(result)
