from crewai import Crew, Process
from agents import create_agents
from tasks import create_tasks
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")


def create_crew(llm, user_prompt):

# unpacking the return agents
    (
        requirement_agent,
        planning_agent,
        architect_agent,
        flow_agent,
        final_agent
    ) = create_agents(llm)

    tasks = create_tasks(
        requirement_agent,
        planning_agent,
        architect_agent,
        flow_agent,
        final_agent,
        user_prompt
    )

    crew = Crew(
        agents=[
            requirement_agent,
            planning_agent,
            architect_agent,
            flow_agent,
            final_agent
        ],
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )

    return crew



def main():
    llm = ChatGroq(
        model="groq/llama-3.1-8b-instant",

        temperature=0.1,
        api_key=groq_api_key
    )

    user_prompt = input("Enter your system requirement: ")

    crew = create_crew(llm=llm, user_prompt=user_prompt)

    result = crew.kickoff()

    print("\n========== FINAL SYSTEM DESIGN DOCUMENT ==========\n")
    print(result)

    with open("final_output.md", "w") as f:
        f.write(result)

if __name__ == "__main__":
    main()