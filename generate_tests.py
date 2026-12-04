import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Please check your .env file.")

client = genai.Client(api_key=api_key)

def generate_test_cases():
    # Read software requirements
    with open("docs/requirements.txt", "r", encoding="utf-8") as file:
        requirements_text = file.read()

    prompt = f"""
    You are a Senior QA Automation Engineer. Analyze the following software requirements 
    and generate comprehensive Positive and Negative test cases.

    Format each test case cleanly in Markdown with:
    - Test Case ID (e.g., TC_001)
    - Scenario Type (Positive / Negative)
    - Title
    - Preconditions
    - Test Steps
    - Test Data
    - Expected Result

    Requirements:
    {requirements_text}
    """

    print("Sending requirements to Gemini API...")
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    output_path = "docs/generated_test_cases.md"
    with open(output_path, "w", encoding="utf-8") as out_file:
        out_file.write("# AI-Generated Test Cases\n\n")
        out_file.write(response.text)

    print(f"Success! Test cases saved to {output_path}")

if __name__ == "__main__":
    generate_test_cases()