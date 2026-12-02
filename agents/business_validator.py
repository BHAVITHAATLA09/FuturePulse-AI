
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def business_validation_agent(opportunities, location, budget):

    prompt = f"""
    You are the Business Validation Agent of FuturePulse AI.

    Location: {location}
    Available Budget: {budget}

    BUSINESS OPPORTUNITIES:
    {opportunities}

    Evaluate each business idea based on:

    1. Market demand
    2. Competition
    3. Investment requirements
    4. Potential profitability
    5. Main business risks
    6. Practical feasibility

    Give each idea a feasibility rating out of 10.

    Explain the reasons behind every rating.
    Clearly distinguish facts from assumptions.
    Do not invent competitor data, prices or profit figures.
    Do not guarantee business success.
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

    sample_opportunities = """
    1. Affordable healthy snacks for college students.
    2. Fresh juice delivery near colleges.
    3. Budget-friendly student meal subscriptions.
    """

    result = business_validation_agent(
        sample_opportunities,
        "Andhra Pradesh, India",
        "Low budget"
    )

    print("\n FUTUREPULSE AI - BUSINESS VALIDATION REPORT\n")
    print(result)
