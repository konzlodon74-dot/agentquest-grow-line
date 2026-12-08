import os

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("Give every daily check-in a visible streak flame that freezes once a week, and let badge holders gift one freeze to a friend, turning rescue into recruitment and mints into a social habit.\n")


if __name__ == "__main__":
    main()
