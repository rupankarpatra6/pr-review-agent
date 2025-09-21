# report_generator.py
def generate_report(file_reviews, ai_feedbacks):
    report = "### Pull Request Review Report\n\n"

    for i, review in enumerate(file_reviews):
        report += f"#### File: {review['filename']}\n"
        report += f"**Linting Feedback:**\n```\n{review['lint']}\n```\n"
        report += f"**AI Suggestions:**\n{ai_feedbacks[i]}\n\n"

    return report
