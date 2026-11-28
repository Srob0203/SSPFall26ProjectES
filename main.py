from argparse import ArgumentParser
from transformers import pipeline
from extractor.extractor import extract_text_from_two_pdfs, extract_kdes, text_dump
from extractor.extractor_test_cases import extractor_test
import comparator.comparator as comparator
import executor
import testTask3
import testTask2
import os

def main():
    parser = ArgumentParser(description='Please add two appropriate PDF file paths')
    parser.add_argument('path1', nargs='?', help='Path to the first PDF file')
    parser.add_argument('path2', nargs='?', help='Path to the second PDF file')
    parser.add_argument("-t", "--test", choices=["Extractor", "Comparator", "Executor"], help=f"Choose what functions to test")
    args = parser.parse_args()
    
    

    if args.test == "Extractor":
        extractor_test()
        return
    if args.test == "Comparator":
        testTask2.testTask2()
        return
    if args.test == "Executor":
        testTask3.testTask3()
        return

    if args.test is None and (args.path1 is None or args.path2 is None):
            parser.error("Pass two documents to compare")

    
    path1 = args.path1
    path2 = args.path2

    try:
        sections_from_passed_documents = extract_text_from_two_pdfs(path1, path2)
        pipe = pipeline("text-generation", model="google/gemma-3-1b-it", device_map="auto", dtype="auto", token=os.getenv("HF_TOKEN"))
        KDEs_found_in_documents = extract_kdes(sections_from_passed_documents, pipe)
        text_dump(KDEs_found_in_documents)
        diff1, diff2 =comparator.run_comparator(KDEs_found_in_documents)
        executor.run_executor(diff1, diff2)
        print("Program executed successfully. Results have been generated at results.csv")


    except Exception as error:
        raise RuntimeError(f"Failed to finish comparing both documents: {error}") from error

if __name__ == "__main__":
    exit(main())