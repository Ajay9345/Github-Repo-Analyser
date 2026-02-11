from crewai import Task

read_task = Task(
    description="""
    Analyze the repository code and explain:
    - architecture
    - main features
    - tech stack
    """,
    expected_output="Detailed explanation of repo structure and features",
    agent=None
)

bug_task = Task(
    description="""
    Identify:
    - bugs
    - security issues
    - bad practices
    - performance problems
    Provide as numbered issue list.
    """,
    expected_output="List of issues with explanation and fixes",
    agent=None
)

doc_task = Task(
    description="""
    Generate professional README with:
    - title
    - description
    - installation
    - usage
    - folder structure
    """,
    expected_output="Complete README markdown content",
    agent=None
)

test_task = Task(
    description="""
    Generate unit tests using pytest for main functions.
    """,
    expected_output="Python pytest test cases",
    agent=None
)
