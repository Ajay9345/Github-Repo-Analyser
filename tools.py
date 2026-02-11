import requests
import base64

def fetch_github_repo(repo_url):
    """
    Reads all files from a public GitHub repo
    """
    repo_api = repo_url.replace("github.com", "api.github.com/repos") + "/contents"

    response = requests.get(repo_api)
    files = response.json()

    code_data = ""

    for file in files:
        if file["type"] == "file":
            content = requests.get(file["download_url"]).text
            code_data += f"\n\n# FILE: {file['name']}\n{content}"

    return code_data
