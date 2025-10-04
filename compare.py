import difflib

def compare_files(original_path: str, extracted_path: str):
    with open(original_path, encoding="utf-8") as f1, open(extracted_path, encoding="utf-8") as f2:
        original = f1.readlines()
        extracted = f2.readlines()

    diff = difflib.unified_diff(
        original, extracted,
        fromfile="Original",
        tofile="Extracted",
        lineterm=""
    )

    print("\n🔍 Differences between files:\n")
    for line in diff:
        print(line)

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Compare original and extracted text files")
    parser.add_argument("--original", required=True, help="Path to original .txt file")
    parser.add_argument("--extracted", required=True, help="Path to extracted .txt file")

    args = parser.parse_args()
    compare_files(args.original, args.extracted)
