# rule_checker.py
import subprocess

def run_pylint(file_path):
    try:
        result = subprocess.run(
            ["pylint", file_path, "--disable=R,C"],  # disable warnings/conventions
            capture_output=True, text=True
        )
        return result.stdout
    except Exception as e:
        return str(e)

# Example test
if __name__ == "__main__":
    print(run_pylint("sample.py"))
