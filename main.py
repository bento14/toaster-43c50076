"""The Funniest One-Line Excuse Your Toaster Gave (make.fun).

Second editing pass (copywriter 5-pass edit): the first draft ran
over the 160-character gate and buried the punchline. Cut ~25% --
"completely", "for years you have", "kitchen", "ever", "today" --
so the excuse lands first, the piggy-bank picture second, and
"the crumbs finally unionized" closes the line. "Crumb tray"
became "tray": the crumbs in the punchline set the picture.
"""

# Three beats: the excuse, the resented habit, the punchline.
EXCUSE = "I burned your toast black because you shake me upside down over the sink like a piggy bank instead of emptying my tray"
PUNCHLINE = "the crumbs finally unionized"
LINE = f"{EXCUSE}—{PUNCHLINE}."

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
