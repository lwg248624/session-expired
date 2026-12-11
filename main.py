import os

LINE = (
    "Your session expired while you were writing the message it took you months to find the courage to send. "
    "Please log in again; courage doesn't autosave."
)


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
