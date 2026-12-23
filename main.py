ENTRY = "3 p.m. check-in: I'm empty, you're blinking at spreadsheets—refill me before we both file for unemployment."

def main():
    assert len(ENTRY) <= 160, f"ENTRY too long: {len(ENTRY)} characters"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
