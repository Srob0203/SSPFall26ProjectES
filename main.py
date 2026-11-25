from argparse import ArgumentParser
from extractor import extract_text_from_two_pdfs, extract_kdes, text_dump
from transformers import pipeline

def main():
    parser = ArgumentParser(description='Please add two appropriate PDF file paths')
    parser.add_argument('path1', type=str, help='Path to the first PDF file')
    parser.add_argument('path2', type=str, help='Path to the second PDF file')
    args = parser.parse_args()
    path1 = args.path1
    path2 = args.path2
    try:
        sections_from_passed_documents = extract_text_from_two_pdfs(path1, path2)
        pipe = pipeline("text-generation", model="google/gemma-3-1b-it", device_map="auto", dtype="auto")
        KDEs_found_in_documents = extract_kdes(sections_from_passed_documents, pipe)
        text_dump(KDEs_found_in_documents)
    except Exception as error:
        raise RuntimeError(f"Failed to finish comparing both documents: {error}") from error

if __name__ == "__main__":
    exit(main())