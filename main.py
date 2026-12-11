"""An it-works-on-my-machine excuse entry about machine-specific configuration."""

import os


ENTRY = "It works on my machine because the config lives in ~/Desktop/final_FINAL2; production made the mistake of being a different machine."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
