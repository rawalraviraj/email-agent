import os
os.environ["CREWAI_TELEMETRY"] = "false"

from dotenv import load_dotenv
from crewai import LLM, Agent, Task, Crew

load_dotenv()

# Initialize LLM once
llm = LLM(
    "gemini/gemini-3-flash-preview",
    temperature=0.1
)

email_assistant = Agent(
    role="email_assistant",
    goal="Improve emails and make them sound more professional",
    backstory="A highly experienced communication expert skilled in professional email writing",
    verbose=False,
    llm=llm
)

def rewrite_email(original_email: str) -> str:
    task = Task(
        agent=email_assistant,
        description=f"""
        Rewrite the following email to make it more professional and polished.
        Expand abbreviations and improve clarity.

        Email:
        '''{original_email}'''
        """,
        expected_output="A professional written email with proper formatting."
    )

    crew = Crew(
        agents=[email_assistant],
        tasks=[task],
        verbose=False
    )

    result = crew.kickoff()
    return str(result)
