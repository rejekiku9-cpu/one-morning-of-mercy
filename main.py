import os

LINE = "I didn't oversleep — I covered for you: anyone who cries at 2 a.m. and still sets an alarm for 7 deserves one morning of mercy, and my snooze button agreed."

def main():
    """Write one line <=200 chars to /output/entry.txt for the make.fun one-liner judge."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    assert 1 <= len(LINE) <= 200
    # Judge criteria: first-read laugh, sharp twist, alarm-clock voice, concrete detail

if __name__ == "__main__":
    main()
    print(f"wrote {len(LINE)} chars: {LINE}")