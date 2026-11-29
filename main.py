from argparse import ArgumentParser
from transformers import pipeline
from pathlib import Path
from extractor.extractor import extract_text_from_two_pdfs, extract_kdes, text_dump
from extractor.extractor_test_cases import extractor_test
from comparator.comparator import collect_yaml_files, compare_yaml_files_by_names, compare_yaml_files_by_requirements
from comparator.comparator_test_cases import comparator_test
# import executor
# import testTask3
# import os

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
        comparator_test()
        return
    
    # if args.test == "Executor":
    #     testTask3.testTask3()
    #     return

    if args.test is None and (args.path1 is None or args.path2 is None):
            parser.error("Pass two documents to compare")

    
    path1 = args.path1
    path2 = args.path2

    try:
        sections_from_passed_documents = extract_text_from_two_pdfs(path1, path2)
        pipe = pipeline("text-generation", model="google/gemma-3-1b-it", device_map="auto", dtype="auto", token=os.getenv("HF_TOKEN"))
        KDEs_found_in_documents = extract_kdes(sections_from_passed_documents, pipe)
        text_dump(KDEs_found_in_documents)
        content = collect_yaml_files(Path("cis-r0-kdes.yaml"), Path("cis-r1-kdes.yaml"))
        compare_yaml_files_by_names(content)
        compare_yaml_files_by_requirements(content)
        # executor.run_executor(diff1, diff2)
        print("Program executed successfully. Results have been generated at results.csv")


    except Exception as error:
        raise RuntimeError(f"Failed to finish comparing both documents: {error}") from error

if __name__ == "__main__":
    exit(main())