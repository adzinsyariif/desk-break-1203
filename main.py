import os

TEXT = """Seven-Day Desk-Break Plan (5 minutes or less daily, no equipment)

Mon 10:00: chin tucks x8, shoulder rolls x10, 20-20-20 eye rest (look 20 feet away, 20 seconds).
Tue 14:00: seated twist 20s/side, wrist stretch 15s/side, 4 slow breaths.
Wed 10:00: stand, calf raises x15 holding desk, chest stretch 30s, palm closed eyes 30s.
Thu 14:00: neck side-bend 15s/side, ankle circles x10 each foot, box breathing x4 rounds.
Fri 10:00: shoulder shrugs x10, seated forward fold 30s, distance gaze 1 min.
Sat 11:00: repeat Mon, add 2-min walk.
Sun 11:00: gentle full set at half reps, finish with 6 slow breaths."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
