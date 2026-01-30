from crewai import Task

def create_tasks(requirement_agent, architect_agent, final_agent, user_prompt):

    requirement_task = Task(
        description=f"""
Analyze the following system idea and extract FULL details.

User Input:
{user_prompt}

MANDATORY:
- Functional Requirements (numbered & explained)
- Non-Functional Requirements
- Constraints
- Assumptions

Do NOT summarize.
""",
        expected_output="A detailed and structured requirements document.",
        agent=requirement_agent
    )

    architecture_task = Task(
        description="""
Based strictly on the extracted requirements, design the COMPLETE system.

Include ALL:
1. High-Level System Approach
2. System Architecture Overview
3. Module Breakdown (each module explained)
4. Component Interactions
5. Data Flow
6. Step-by-Step System Workflow
7. Security Design
8. Scalability Design
""",
        expected_output="A full system architecture explanation.",
        agent=architect_agent,
        context=[requirement_task]
    )

    final_task = Task(
        description="""
Create a FULL SYSTEM DESIGN DOCUMENT in MARKDOWN.

MANDATORY SECTIONS:
1. Project Overview (2–3 paragraphs)
2. Problem Statement
3. Functional Requirements
4. Non-Functional Requirements
5. Constraints
6. Assumptions
7. System Architecture Overview
8. Module-wise Explanation
9. Component Interactions
10. Data Flow Explanation
11. Step-by-Step Workflow
12. Security Considerations
13. Scalability Considerations
14. Conclusion

Rules:
- DO NOT summarize
- DO NOT skip any section
- Write detailed explanations
- Output ONLY markdown
""",
        expected_output=(
            "A long, detailed markdown system design document suitable "
            "for a final-year project submission."
        ),
        agent=final_agent,
        context=[requirement_task, architecture_task]
    )

    return [requirement_task, architecture_task, final_task]
