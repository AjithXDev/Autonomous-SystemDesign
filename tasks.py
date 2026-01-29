from crewai import Task


def create_tasks(
    requirement_agent,
    planning_agent,
    architect_agent,
    flow_agent,
    final_agent,
    user_prompt
):

    requirement_task = Task(
        description=(
            f"Analyze the following user input and extract structured requirements:\n\n"
            f"User Input: {user_prompt}\n\n"
            "Identify:\n"
            "- Functional Requirements\n"
            "- Non-Functional Requirements\n"
            "- Constraints\n"
            "- Assumptions"
        ),
        expected_output=(
            "A structured list containing functional requirements, "
            "non-functional requirements, constraints, and assumptions."
        ),
        agent=requirement_agent
    )

    planning_task = Task(
        description=(
            "Create a detailed system plan strictly based on the extracted requirements. "
            "Include:\n"
            "- High-level system approach\n"
            "- Recommended technology stack\n"
            "- Architectural strategy"
        ),
        expected_output=(
            "A clear and logical system plan including architecture choice and tech stack."
        ),
        agent=planning_agent,
        context=[requirement_task]
    )

    system_design_task = Task(
        description=(
            "Design the complete system architecture based on the system plan. "
            "Include:\n"
            "- System architecture overview\n"
            "- Module breakdown\n"
            "- Component interactions\n"
            "- Data flow between components"
        ),
        expected_output=(
            "A comprehensive system architecture with clearly defined modules and interactions."
        ),
        agent=architect_agent,
        context=[planning_task]
    )

    flow_task = Task(
        description=(
            "Explain how the system works from start to end in a step-by-step manner. "
            "Describe user actions and system responses clearly."
        ),
        expected_output=(
            "A clear, easy-to-understand step-by-step operational workflow."
        ),
        agent=flow_agent,
        context=[system_design_task]
    )

    final_document_task = Task(
        description=(
            "Combine all previous outputs into a professional system design document. "
            "The document should include:\n"
            "- Project Overview\n"
            "- Problem Statement\n"
            "- Requirements\n"
            "- System Architecture\n"
            "- Process Flow\n"
            "- Conclusion"
        ),
        expected_output=(
            "A complete, well-structured, and implementation-ready system design document."
        ),
        agent=final_agent,
        context=[
            requirement_task,
            planning_task,
            system_design_task,
            flow_task
        ]
    )

    return [
        requirement_task,
        planning_task,
        system_design_task,
        flow_task,
        final_document_task
    ]
