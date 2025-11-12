import re

# Read from sample.txt
with open("sample.txt", "r") as file:
    content = file.read()

# Regex pattern for email
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
emails = re.findall(email_pattern, content)

# Save to output.txt
with open("output.txt", "w") as output:
    for email in emails:
        output.write(email + "\n")

print(f"✅ Extracted {len(emails)} email(s) and saved to output.txt")