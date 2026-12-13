import os

LINE = "My AI coworker finished the report, cited three sources, and scheduled a meeting to apologize to all three."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
