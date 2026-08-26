# Job Application Screener

A small tool that uses an LLM to extract structured information from messy, unstructured candidate cover letters — turning free-form text into clean, usable data.

## What it does

Given a candidate's cover letter or intro message, the script extracts:
- **Years of experience** (as a number)
- **Main skill** (a short summary phrase)
- **Whether salary expectations were mentioned** (true/false)

This demonstrates using structured JSON output from an LLM API, so the extracted data can be reliably plugged into other code — a dashboard, a database, a filtering/sorting tool — instead of requiring a human to read every application manually.

## Example

**Input:**
> "I've been working as a backend developer for about 4 years now, mostly with Python and Django. I'm super passionate about clean code and scalable systems."

**Output:**
```json
{
  "years_of_experience": 4,
  "main_skill": "backend developer",
  "mentions_salary_expectation": false
}
```

## How to run it

1. Clone this repo and navigate into it
2. Create a virtual environment and activate it:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install openai python-dotenv
   ```
4. Create a `.env` file in the project root with your API key:
   ```
   GEMINI_API_KEY=your_key_here
   ```
5. Run the script:
   ```bash
   python job_screener.py
   ```

## Tech used

- Python
- Google Gemini API (via OpenAI-compatible endpoint)
- `python-dotenv` for safe API key management

## What I learned

Building this helped me practice prompting an LLM to return **strictly structured JSON** instead of free-form text, and safely parsing that response with `json.loads()`. This is a core pattern for making LLM output usable inside real applications, rather than something only a human can read.