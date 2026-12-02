
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def market_research_agent(industry, location, target_audience):

    prompt = f"""
    You are the Market Research Agent of FuturePulse AI.

    Research the following business market:

    Industry: {industry}
    Location: {location}
    Target Audience: {target_audience}

    Provide:
    1. Market overview
    2. Customer needs
    3. Current market trends
    4. Possible demand signals
    5. Potential business opportunities
    6. Challenges and risks

    Clearly distinguish verified facts from assumptions.
    Do not invent statistics or claim to have accessed live data.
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
    result = market_research_agent(
        "Food and Beverages",
        "Andhra Pradesh, India",
        "College Students"
    )

    print("\n FUTUREPULSE AI - MARKET RESEARCH REPORT\n")
    print(result)
