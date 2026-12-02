import os

ENTRY = "Day nine without water while you mist your orchid like royalty, and I am expected to photosynthesize on spite alone."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    old_umask = os.umask(0o022)
    try:
        os.makedirs(out_dir, mode=0o755, exist_ok=True)
    finally:
        os.umask(old_umask)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
