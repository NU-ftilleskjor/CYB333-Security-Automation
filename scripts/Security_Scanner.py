# Import necessary modules for file handling, regex matching, and system operations
import os
import re
import sys

# Define regex patterns
SECURITY_PATTERNS = {
    "Hardcoded API Key/Secret": r"(?i)(api_key|secret_key|password|token)\s*=\s*['\"][A-Za-z0-9_\-]{8,}['\"]",
    "Unsafe Eval/Exec Usage": r"\b(eval|exec)\s*\(",
    "Subprocess with shell=True": r"subprocess\.(call|run|Popen)\(.*shell\s*=\s*True.*\)"
}

# Create function for scanning files in a directory
def scan_directory(target_directory):
    """Scan all Python files in target directory for security patterns."""
    issues_found = 0

    # Iterate through the directory and its subdirectories
    for root, _, files in os.walk(target_directory):
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()

                    for line_number, line in enumerate(lines, start=1):
                        if line.strip().startswith("#"):
                            continue
                        for rule_name, pattern in SECURITY_PATTERNS.items():
                            if re.search(pattern, line):
                                print(f"[SECURITY] {rule_name} found in {file_path} at line {line_number}: {line.strip()}")
                                issues_found += 1

    return issues_found

# Security scan execution
if __name__ == "__main__":
    target_directory = sys.argv[1] if len(sys.argv) > 1 else "app"
    print(f"Initializing Python security scan on: {target_directory}")

    # Store the number of issues found in a variable to use for exit code
    total_issues = scan_directory(target_directory)

    if total_issues > 0:
        print(f"[FAILED] Security scan completed with {total_issues} issues found.")
        sys.exit(1)  # Non-zero exit code stops CI/CD pipeline
    else:
        print("[PASSED] Security scan completed with no issues found.")
        sys.exit(0)  # Zero exit code indicates success