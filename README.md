# Autonomous Requirement-to-System Design Agent (CrewAI)

## 📌 Overview
This project is an **Autonomous Multi-Agent AI System** built using **CrewAI** that converts a natural language project idea into a **complete system design document**.

The system mimics a real software engineering workflow by distributing responsibilities across multiple specialized AI agents such as Requirement Analyst, Planner, Architect, Process Explainer, and Documentation Agent.

---

## 🎯 Problem Statement
In real-world software development, converting a vague idea into a structured system design requires:
- Requirement analysis
- System planning
- Architecture design
- Workflow explanation
- Professional documentation

This process is time-consuming and depends on multiple experts.  
This project automates the entire pipeline using AI agents.

---

## 🧠 Solution Approach
The solution uses **CrewAI’s sequential multi-agent orchestration** model.

Each agent:
- Has a specific role and responsibility
- Uses the same LLM
- Passes its output as context to the next agent

This ensures structured reasoning and deterministic output.

---

## 🤖 Agents Used

### 1. Requirement Analysis Agent
- Extracts functional requirements
- Extracts non-functional requirements
- Identifies constraints and assumptions

### 2. System Planning Agent
- Creates high-level system approach
- Recommends technology stack
- Defines architectural strategy

### 3. System Architect Agent
- Designs overall system architecture
- Defines modules and components
- Explains component interactions and data flow

### 4. Process Flow Explanation Agent
- Explains system workflow step-by-step
- Focuses on clarity for both technical and non-technical users

### 5. Documentation & Synthesis Agent
- Consolidates all outputs
- Produces a professional system design document

---

## 🔁 Execution Flow

User Input
↓
Requirement Analysis Agent
↓
System Planning Agent
↓
System Architect Agent
↓
Process Flow Explanation Agent
↓
Final System Design Document


---

## 🛠️ Technologies Used
- Python
- CrewAI
- Groq LLM (llama-3.1-8b-instant)
- LangChain
- python-dotenv

---

## 📂 Project Structure

Autonomous_System_Design/
│
├── agents.py # Agent definitions
├── tasks.py # Task definitions
├── crew.py # Crew orchestration
├── main.py # Entry point
├── requirements.txt
├── final_output.md # Generated system design
└── README.md


---

## 🚀 Key Highlights
- Multi-agent AI orchestration  
- Sequential reasoning pipeline  
- Real-world system design automation  
- Resume and interview-ready project  
- Domain-independent architecture  

---


## 🏁 Conclusion
This project demonstrates how multiple AI agents can collaboratively perform complex engineering tasks that traditionally require human teams. It showcases practical skills in **AI orchestration, system design, and applied large language models**, making it a strong industry-ready project.
