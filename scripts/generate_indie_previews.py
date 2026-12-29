"""Create the README previews with fictional contribution counts (no API calls)."""
import datetime as dt
from pathlib import Path
import random
from indie_garden import SCENES, render_garden, render_banner

ROOT = Path(__file__).resolve().parents[1]

def sample_calendar():
    rng = random.Random("garden-preview")
    start = dt.date(2025, 12, 28)
    weeks = []
    for col in range(53):
        days = []
        for row in range(7):
            n = rng.choice([1,2,3,5,8,12]) if rng.random() < .43 else 0
            days.append({"date":(start + dt.timedelta(days=col*7+row)).isoformat(),
                         "weekday":row, "contributionCount":n})
        weeks.append({"contributionDays":days})
    return {"weeks": weeks}

def main():
    (ROOT / "docs").mkdir(exist_ok=True)
    for scene in SCENES:
        (ROOT / "docs" / f"demo-garden-{scene}.svg").write_text(
            render_garden(sample_calendar(), scene, seed="demo"), encoding="utf-8")
        (ROOT / "docs" / f"demo-banner-{scene}.svg").write_text(
            render_banner(scene, "Your Name", "create, grow, repeat."), encoding="utf-8")

if __name__ == "__main__":
    main()
