"""Export a short Markdown note using local configuration."""
# Generated with ChatGPT
import argparse
import json
from datetime import date
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title")
    parser.add_argument("text")
    args = parser.parse_args()
    config = json.loads(Path(__file__).with_name("config.json").read_text(encoding="utf-8"))
    stamp = date.today().strftime(config["date_format"])
    author = config.get("publish_as", config["author"])
    output = Path(__file__).parent / config["output_dir"]
    output.mkdir(exist_ok=True)
    path = output / f"{stamp}.md"
    path.write_text(f"# {args.title}\n\nAuthor: {author}\n\n{args.text}\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
