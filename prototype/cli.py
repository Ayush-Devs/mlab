import argparse
import json
from prototype.pipeline import run_pipeline, retry_exports
import os

def main():
    parser = argparse.ArgumentParser(description="Run Murakami prototype test")
    parser.add_argument("--target", default="google.com", help="Target to test")
    parser.add_argument("--type", default="ping", help="Test type (ping/http/dns)")
    parser.add_argument("--file", help="Path to optional file to include in test")
    parser.add_argument("--retry", action="store_true", help="Retry any failed exports")
    args = parser.parse_args()

    file_content = None
    if args.file:
        if os.path.exists(args.file):
            with open(args.file, "r") as f:
                file_content = f.read()
            print(f"[CLI] Loaded file: {args.file}")
        else:
            print(f"[CLI] File not found: {args.file}")

    if args.retry:
        print("[CLI] Retrying queued failed exports...")
        retry_exports()
    else:
        result = run_pipeline(args.target, args.type, file_content)
        print("[CLI] Test result:")
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()