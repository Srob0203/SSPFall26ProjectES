from argparse import ArgumentParser
from extractor.extractor import extractor
from extractor.extractor_test_cases import extractor_test
from comparator.comparator import comparator
from comparator.comparator_test_cases import comparator_test
from executor.executor import executor
from executor.testTask3 import testTask3
# import testTask3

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
    
    if args.test == "Executor":
         testTask3()
         return

    if args.test is None and (args.path1 is None or args.path2 is None):
        parser.error("Pass two documents to compare")

    
    path1 = args.path1
    path2 = args.path2

    try:
        extractor(path1, path2)
        comparator()
        executor()
        # print("Program executed successfully. Results have been generated at results.csv")


    except Exception as error:
        raise RuntimeError(f"Failed to finish comparing both documents: {error}") from error

if __name__ == "__main__":
    exit(main())