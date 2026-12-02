from argparse import ArgumentParser
from pathlib import Path
from sys import exit
from extractor.extractor import extractor
from extractor.extractor_test_cases import extractor_test
from comparator.comparator import comparator
from comparator.comparator_test_cases import comparator_test
from executor.executor import executor
from executor.executor_test_cases import executor_test

def main():
    parser = ArgumentParser(description='Please add two appropriate PDF file paths')
    parser.add_argument('path1', nargs='?', help='Path to the first PDF file. Only accepts CIS Docker Benchmark format')
    parser.add_argument('path2', nargs='?', help='Path to the second PDF file. Only accepts CIS Docker Benchmark format')
    parser.add_argument('path3', nargs='?', help='Path to the zip file. Only accepts a zip file of a dokcerfiles folder with Docker Source Files inside')
    parser.add_argument("-t", "--test", type=str, choices=["Extractor", "Comparator", "Executor", "All"], help=f"Choose what functions to test")
    parser.add_argument("-s", "--skip", action="store_true", help="Skip extractor with Gemma. Requires cis-r0-kdes.yaml and cis-r1-kdes.yaml")
    parser.add_argument("-m", "--maxTokens", type=int, default=1024, help="Set the max number of tokens for Gemma. Default is 1024")
    parser.add_argument("-b", "--batch", type=int, default=4, help="Set the batch size for Gemma. Default is 4")
    parser.add_argument("-z", "--zipSize", type=int, default=100, help="Set the amount of Docker files to look at in dockerfiles.zip. If a negative number is passed, it goes through all the Docker files. Default in 100")
    parser.add_argument("-o", "--output", type=str, default="results", help="Set the output filename for the CSV results. Defauls to results")
    args = parser.parse_args()

    if args.test == "Extractor":
        extractor_test()
        return
    
    if args.test == "Comparator":
        comparator_test()
        return
    
    if args.test == "Executor":
        executor_test()
        return

    if args.test == "All":
        extractor_test()
        comparator_test()
        executor_test()
        return

    try:
        current_directory = Path.cwd()
        valid_yaml_files = (current_directory / "cis-r0-kdes.yaml").is_file() and (current_directory / "cis-r1-kdes.yaml").is_file()

        if (args.skip and not valid_yaml_files) or not args.skip:
            if args.skip and not valid_yaml_files:
                print("Cannot skip extractor since files do not exist. Running extractor\n")

            if args.path1 is None or args.path2 is None:
                parser.error("Pass two documents to compare")

            path1 = args.path1
            path2 = args.path2

            yaml1, yaml2 = extractor(path1, path2, args.maxTokens, args.batch)
        else:
            yaml1 = "cis-r0-kdes.yaml"
            yaml2 = "cis-r1-kdes.yaml"

        comparator(yaml1, yaml2)

        if args.path3 is None:
            parser.error("Pass a zip file of dockerfiles to analyze")

        path3 = args.path3

        executor(path3, args.zipSize, args.output.split(".")[0])

        print(f"Program executed successfully. Results have been generated at {args.output.split(".")[0]}.csv")

    except Exception as error:
        raise RuntimeError(f"Failed to finish comparing both documents: {error}") from error

if __name__ == "__main__":
    exit(main())