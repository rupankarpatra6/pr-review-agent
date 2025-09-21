# app.py
import streamlit as st
from github_api import fetch_pr_files
from rule_checker import run_pylint
from ai_reviewer import ai_review
from report_generator import generate_report
import os

st.set_page_config(page_title="PR Review Agent", layout="wide")

st.title("🤖 AI-Powered PR Review Agent")
st.write("Enter a GitHub repository and pull request number to get AI-driven review feedback.")

# Inputs
owner = st.text_input("Repository Owner (e.g., octocat)")
repo = st.text_input("Repository Name (e.g., Hello-World)")
pr_number = st.number_input("Pull Request Number", min_value=1, step=1)
token = st.text_input("GitHub Token (keep private)", type="password")

if st.button("Run Review"):
    if not (owner and repo and pr_number and token):
        st.error("Please fill in all fields.")
    else:
        with st.spinner("Fetching PR files and running review..."):
            try:
                files = fetch_pr_files(owner, repo, pr_number, token)

                file_reviews = []
                ai_feedbacks = []

                for f in files:
                    filename = f["filename"]

                    # Save patch temporarily
                    with open("temp_patch.py", "w") as temp:
                        temp.write(f["patch"])

                    # Rule-based review
                    lint_result = run_pylint("temp_patch.py")

                    # AI review
                    ai_result = ai_review(f["patch"])

                    file_reviews.append({"filename": filename, "lint": lint_result})
                    ai_feedbacks.append(ai_result)

                # Final report
                report = generate_report(file_reviews, ai_feedbacks)

                st.success("Review Completed ✅")
                st.markdown(report)

            except Exception as e:
                st.error(f"Error: {e}")
