from crewai import Agent
from dotenv import load_dotenv
import os

load_dotenv()

groq_llm = "groq/llama-3.1-8b-instant"

code_reader = Agent(
    role="Code Reader",
    goal="Understand entire repository code structure",
    backstory="Expert software engineer who reads large codebases",
    llm=groq_llm,
    verbose=True
)

bug_finder = Agent(
    role="Bug Finder",
    goal="Identify logical bugs, security issues, bad practices",
    backstory="Senior QA and security engineer",
    llm=groq_llm,
    verbose=True
)

doc_writer = Agent(
    role="Documentation Writer",
    goal="Generate professional README",
    backstory="Technical writer specialized in GitHub docs",
    llm=groq_llm,
    verbose=True
)

test_generator = Agent(
    role="Test Case Generator",
    goal="Write unit tests for main functionalities",
    backstory="Expert in pytest and unittest",
    llm=groq_llm,
    verbose=True
)
