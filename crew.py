from crewai import Crew, Process
from agents import create_agents
from tasks import create_tasks
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    llm = ChatGroq(
        model="groq/llama-3.1-8b-instant",
        temperature=0.4,  # ⚠️ rate-limit safe
        api_key=os.getenv("GROQ_API_KEY")
    )

    user_prompt = input("Enter your system requirement: ")

    requirement_agent, architect_agent, final_agent = create_agents(llm)

    tasks = create_tasks(
        requirement_agent=requirement_agent,
        architect_agent=architect_agent,
        final_agent=final_agent,
        user_prompt=user_prompt
    )

    crew = Crew(
        agents=[requirement_agent, architect_agent, final_agent],
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    # 🔥 FIX: CrewOutput → string
    final_output = str(result)

    print("\n========== FINAL SYSTEM DESIGN DOCUMENT ==========\n")
    print(final_output)

    with open("final_output.md", "w", encoding="utf-8") as f:
        f.write(final_output)

if __name__ == "__main__":
    main()
