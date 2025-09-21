# github_api.py
import requests

def fetch_pr_files(owner, repo, pr_number, token):
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/files"
    headers = {"Authorization": f"token {token}"}

    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise Exception(f"Error fetching PR: {response.status_code}, {response.text}")

    files = response.json()
    results = []
    for file in files:
        results.append({
            "filename": file["filename"],
            "status": file["status"],   # added, modified, removed
            "patch": file.get("patch", "")  # diff
        })
    return results

# Quick test
if __name__ == "__main__":
    token = "YOUR_GITHUB_TOKEN"
    data = fetch_pr_files("octocat", "Hello-World", 1, token)
    for f in data:
        print(f["filename"], f["status"])
