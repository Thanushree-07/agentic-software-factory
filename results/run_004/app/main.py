import sys

def main():
    prompt = (
        "Sure! Could you give me a short description of the application you’d like to build?\n"
        "A few sentences about its purpose, main features, and any key constraints (e.g., target users, platforms, performance needs) will help me turn it into a clear, structured set of functional and non‑functional requirements."
    )
    print(prompt)
    # Read user input (multi-line until EOF or empty line)
    print("\nEnter your description (end with an empty line):")
    lines = []
    for line in sys.stdin:
        line = line.rstrip('\n')
        if line == "":
            break
        lines.append(line)
    description = "\n".join(lines)
    if description:
        print("\nThank you! Your description has been captured.")
    else:
        print("\nNo description entered.")

if __name__ == "__main__":
    main()
