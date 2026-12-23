import os


LINE = (
    "I hid your left running sock in my rubber seal as payback for "
    "the coins, hairpins, and one AirPod you fed me in March. "
    "We're even."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
