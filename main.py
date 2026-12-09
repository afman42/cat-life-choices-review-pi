import os


text = "Two stars: career ate his sleep, rent ate his savings, she left—yet he opens my salmon on time. Tragic human, impeccable servant."

assert 1 <= len(text) <= 199
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(text)
