from crewai import Agent

def create_agents(llm):

    requirement_agent = Agent(
        role="Requirement Analysis Agent",
        goal=(
            "Extract COMPLETE and DETAILED functional requirements, "
            "non-functional requirements, constraints, and assumptions "
            "from the user input. Do not summarize."
        ),
        backstory=(
            "You are a senior software requirement analyst. "
            "You always produce structured and detailed requirements."
        ),
        llm=llm,
        verbose=False
    )

    architect_agent = Agent(
        role="System Architect Agent",
        goal=(
            "Design a COMPLETE system architecture based strictly on the requirements. "
            "Explain architecture, modules, interactions, data flow, and workflow in detail."
        ),
        backstory=(
            "You are a senior system architect experienced in hospital and enterprise systems."
        ),
        llm=llm,
        verbose=False
    )

    final_agent = Agent(
        role="Documentation Agent",
        goal=(
            "Generate a FULL, DETAILED, END-TO-END system design document in MARKDOWN. "
            "Do NOT summarize. Do NOT skip sections. "
            "Write as a final-year engineering project report."
        ),
        backstory=(
            "You are a professional technical writer creating academic and enterprise documentation."
        ),
        llm=llm,
        verbose=False
    )

    return requirement_agent, architect_agent, final_agent
