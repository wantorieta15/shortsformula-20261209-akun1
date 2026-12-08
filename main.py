import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00, hidden $ 'My AI farmed while I slept'; "
    "loop 'one move lost.' CAPS: word-by-word bold, yellow $/times, low "
    "BEATS: 2-8s 02:00/03:30/05:00, 8-14s fail, 14-22s fix, 22-30s "
    "balance+'tomorrow?' Re-hook 7s/15s. TOOLS: GPT EL 1.1x, CapCut 9:16. "
    "Series: same alarm"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
