from openai import OpenAI
import json
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client=OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

system_prompt="""you are job application screener,you are reading candidate's messy cover letter/message and exctracts info into json format ONLY:
{"years_of_experience":a number,"main_skill":"a short phrase","mentions_salary_expectation": true or false}
"""
user_in=input("type:")
response=client.chat.completions.create(
    model="gemini-3.6-flash",
    messages=[
        {'role':'system','content':system_prompt},
        {'role':'user','content':user_in}
    ],
    temperature=0.3
)
raw_text=response.choices[0].message.content

data=json.loads(raw_text)
print("years of exp:",data["years_of_experience"])
print("main skills:",data["main_skill"])
print("mention salary expectation:",data["mentions_salary_expectation"])
