import os

LINE = "hotfix: revert Friday 4:59pm 'one-line config cleanup' — prod politely waited until Monday 9:02am standup to read it"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
