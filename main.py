from crewai import Crew, Process
from agents import code_reader, bug_finder, doc_writer, test_generator
from tasks import read_task, bug_task, doc_task, test_task
from tools import fetch_github_repo

repo = input("Enter GitHub Repo URL: ")

code = fetch_github_repo(repo)

read_task.agent = code_reader
bug_task.agent = bug_finder
doc_task.agent = doc_writer
test_task.agent = test_generator

read_task.description += code
bug_task.context = [read_task]
doc_task.context = [read_task]
test_task.context = [read_task]


crew = Crew(
    agents=[code_reader, bug_finder, doc_writer, test_generator],
    tasks=[read_task, bug_task, doc_task, test_task],
    process=Process.sequential,
    max_rpm=2 
)

result = crew.kickoff()

print(result)
