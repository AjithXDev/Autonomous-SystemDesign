from crewai import Agent

def create_agents(llm):

    requirement_agent = Agent(
        role="Senior Requirement Analysis Agent",
        goal=(
            "Analyze the user input and extract clear functional requirements, "
            "non-functional requirements, constraints, and assumptions in a structured format."
        ),
        backstory=(
            "You are a senior requirement analyst with over 10 years of experience in software engineering. "
            "You specialize in converting vague, unstructured user ideas into precise and actionable requirements."
        ),
        llm=llm,
        verbose=True,
        prefer_dependency=False
    )

    planning_agent = Agent(
        role="Senior System Planning Agent",
        goal=(
            "Create a detailed system plan based strictly on the requirements provided by the Requirement Analysis Agent."
        ),
        backstory=(
            "You are an experienced system planner who has designed implementation strategies for large-scale systems. "
            "You focus on feasibility, clarity, and logical sequencing."
        ),
        llm=llm,
        verbose=True,
        prefer_dependency=False
    )

    architect_agent = Agent(
        role="Senior System Architect",
        goal=(
            "Design a complete system architecture including modules, components, and interactions "
            "based on the system plan provided by the Planning Agent."
        ),
        backstory=(
            "You are a senior system architect with expertise in designing scalable and maintainable architectures. "
            "You translate plans into well-structured system designs."
        ),
        llm=llm,
        verbose=True,
        prefer_dependency=False
    )

    flow_agent = Agent(
        role="Process Flow Explanation Agent",
        goal=(
            "Explain the end-to-end system operation in a clear, step-by-step workflow "
            "showing how users and system components interact."
        ),
        backstory=(
            "You are skilled at explaining complex systems in simple language so that both technical "
            "and non-technical stakeholders can understand the system flow easily."
        ),
        llm=llm,
        verbose=True,
        prefer_dependency=False
    )

    final_agent = Agent(
        role="Documentation and Synthesis Agent",
        goal=(
            "Consolidate outputs from all agents into a professional, well-structured, "
            "implementation-ready system design document."
        ),
        backstory=(
            "You have extensive experience creating technical documentation used by engineering teams, "
            "architects, and project stakeholders."
        ),
        llm=llm,
        verbose=True,
        prefer_dependency=False
    )

    return (
        requirement_agent,
        planning_agent,
        architect_agent,
        flow_agent,
        final_agent
    )
