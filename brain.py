import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Initialize the 2026 Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def get_emergency_advice(issue):
    try:
        # This is where we update the 'contents' to be a Generalist Specialist
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=f"""
            You are an All-Hazards Emergency Specialist. 
            Analyze this crisis: '{issue}'

            Return a JSON object with these exact keys:
            1. 'type': (e.g., Fire, Medical, Technical, Natural Disaster)
            2. 'severity': (A number 1-5)
            3. 'steps': (A list of 3-5 immediate life-saving actions)
            4. 'summary': (A brief 1-sentence explanation of the danger)

            Strictly return JSON only. No extra text.
            """,
        )
        return response.text
    except Exception as e:
        return f'{{"error": "{str(e)}"}}'
