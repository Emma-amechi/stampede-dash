"""Generate the public Stampede Dash game from the signed-in source."""
from pathlib import Path
import argparse
from security_check import with_policy

def build(source, output):
    if source.resolve() == output.resolve():
        raise ValueError("Choose a separate public output file.")
    document = source.read_text(encoding="utf-8")
    marker = "window.SD_PUBLIC = location.hostname.endsWith('.github.io') || window.SD_PUBLIC !== false || !window.claude?.use;"
    if document.count(marker) != 1:
        raise ValueError("Expected one host mode marker. No output written.")
    result = document.replace(marker, "window.SD_PUBLIC = true;")
    output.write_text(with_policy(result, output.name), encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.source, args.output)
