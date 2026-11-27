from dotenv import load_dotenv
load_dotenv()
import datetime
from google import genai
from google.genai import types

client = genai.Client()  # Reads the key from the GEMINI_API_KEY environment variable

# Copy the exact model name from https://aistudio.google.com (names change often).
# If you get a "model not found" error, replace the name below with a newer Flash model.
MODEL = "gemini-3.8-flash"


SYSTEM = f"""Today's date is {datetime.date.today()}.
You are a Scholarship Finder Agent. When you receive a student's profile:
1. Use Google Search to find 6-8 scholarships that match the profile (HEC, Chevening, DAAD, Fulbright, Commonwealth, Erasmus, university-specific scholarships, etc.).
2. For each scholarship, read the OFFICIAL page and extract the eligibility criteria and the deadline.
3. Match each scholarship against the student's profile and label it ELIGIBLE / MAYBE / NOT ELIGIBLE, with the reason.
4. At the end, give a markdown table with these columns: Scholarship | Country | Status | Deadline | Reason | Official link
5. For every ELIGIBLE or MAYBE scholarship, give an application checklist (documents, essays, IELTS/TOEFL, references, work experience).
If a deadline cannot be confirmed, clearly write "not confirmed". Never guess.
Reply in English."""


def run_agent(profile: str) -> str:
    resp = client.models.generate_content(
        model=MODEL,
        contents=f"My profile: {profile}",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM,
            tools=[types.Tool(google_search=types.GoogleSearch())],
        ),
    )
    return resp.text


if __name__ == "__main__":
    degree = input("Degree (e.g. BS Computer Science): ")
    cgpa = input("CGPA: ")
    city = input("City: ")
    goal = input("Goal (e.g. Masters in UK/Germany): ")
    print("\nAgent is searching...\n")
    print(run_agent(f"{degree}, CGPA {cgpa}, {city}, {goal}"))
