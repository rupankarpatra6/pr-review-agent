# main.py
import os
from github_api import fetch_pr_files
from rule_checker import run_pylint
from ai_reviewer import ai_review
from report_generator import generate_report


def main():
    # --- Inputs ---
    owner = input("Enter GitHub repo owner (e.g., octocat): ").strip()
    repo = input("Enter GitHub repo name (e.g., Hello-World): ").strip()
    pr_number = int(input("Enter PR number: ").strip())

    # Get GitHub token (prefer env var for safety)
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        token = input("Enter your GitHub Token: ").strip()

    if not token:
        print("⚠️ ERROR: GitHub token not provided.")
        return

    # --- Fetch PR files ---
    try:
        print("\n🔍 Fetching PR files...")
        files = fetch_pr_files(owner, repo, pr_number, token)
    except Exception as e:
        print(f"⚠️ ERROR: Could not fetch PR files. Details: {e}")
        return

    # --- Review each file ---
    file_reviews = []
    ai_feedbacks = []

    for f in files:
        filename = f["filename"]
        print(f"\n📂 Reviewing file: {filename}")

        # Lint only if it's Python
        if filename.endswith(".py"):
            with open("temp_patch.py", "w", encoding="utf-8") as temp:
                temp.write(f["patch"])
            lint_result = run_pylint("temp_patch.py")
        else:
            lint_result = "Skipped (not a Python file)"

        # AI review (with safe fallback)
        ai_result = ai_review(f["patch"]) or "⚠️ No AI feedback generated."

        file_reviews.append({"filename": filename, "lint": lint_result})
        ai_feedbacks.append(ai_result)

    # --- Generate final report ---
    print("\n📑 Generating review report...\n")
    report = generate_report(file_reviews, ai_feedbacks)

    print(report)


if __name__ == "__main__":
    main()
