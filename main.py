from pathlib import Path

text = Path(__file__).with_name("entry.txt").read_bytes()
dst = Path("/output/entry.txt")
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_bytes(text)
