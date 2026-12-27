from pathlib import Path

LINE = "I warned you at 20%, 15%, then 12% — after that I wasn't dying, I was filing for divorce from your flashlight."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
