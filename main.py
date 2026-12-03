import os

TEXT = """Seven-Day Desk-Break Plan (each day 5 minutes or less, no equipment)

Day 1 Eyes (mid-morning): look at something 20 feet away for 20 seconds, 3 times; palm your closed eyes 30 seconds; slow blinks x10; drop shoulders x5.
Day 2 Neck and shoulders (after lunch): chin tucks x8; ear toward shoulder 15 seconds each side; shoulder shrugs x10; shoulder rolls x8.
Day 3 Back (mid-afternoon): seated spinal twist 20 seconds each side; seated cat-cow x6; chest opener holding chair back 30 seconds.
Day 4 Wrists and hands (mid-morning): wrist circles x10 each way; prayer stretch 20 seconds; finger fans x10; shake hands loose 10 seconds.
Day 5 Legs (after lunch): standing calf raises holding desk x15; ankle circles x10 each foot; seated march 30 seconds.
Day 6 Breathing reset (mid-afternoon): box breathing in-hold-out-hold 4 counts each, x4 rounds; long slow exhales x6; shoulder rolls x8.
Day 7 Mix (any break): your favourite move from each day above, then a 2-minute walk to get water."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
