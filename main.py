import os

LINE = "Over the next 12 months, Bitcoin will outperform AI stocks as runaway power bottlenecks crush their high valuations.\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    if not (1 <= len(LINE) <= 180 and LINE.count("\n") == 1 and LINE.endswith("\n")):
        raise ValueError("Invalid length or newline count")

    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
        except Exception:
            pass

    print(f"Entry successfully written to {path}: {LINE}")


if __name__ == "__main__":
    main()
