import subprocess
import pandas as pd
import zipfile
import json
import pathlib
from yaml import scan

#create function that takes two txt files as input
def collect_txt_files(file1_path, file2_path):
    with open(file1_path, 'r') as file1:
        name_lines = file1.readlines()

    with open(file2_path, 'r') as file2:
        req_lines = file2.readlines()

    return name_lines, req_lines

#use output from compare_txt_files to check if there are any differences
def check_differences(name_lines, req_lines):

    output_file = "results.txt"

    # Check whether both reports indicate no differences.
    if (
        "".join(name_lines).strip() == "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES"
        and "".join(req_lines).strip() == "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS"
    ):
        result = "NO DIFFERENCES FOUND"
        with open(output_file, "w", encoding="utf-8") as file:
                        file.write(result + "\n")
                
        return output_file

    else:
        # Combine the report contents, excluding section headings.
        entries = []

        for line in name_lines:
            if line.strip() not in ("Only in data1:", "Only in data2:"):
                entries.append(line)

        for line in req_lines:
            if line.strip() not in ("Only in data1:", "Only in data2:"):
                entries.append(line)

    final_text = "\n".join(entries).lower()

    mapped_rules = set()

# CIS 4.1: Ensure container processes do not have root privileges.
    if (
        "ensure that a user for the container has been created" in final_text
        or "ensure container processes do not have root privileges" in final_text
    ):
        mapped_rules.add("DL3002")

# CIS 4.6: Add HEALTHCHECK instruction.
    if (
        "healthcheck instruction" in final_text
        or "add healthcheck instruction" in final_text
    ):
        mapped_rules.add("DL3057")

# CIS 4.9: Use COPY instead of ADD.
    if (
        "copy is used instead of add" in final_text
        or "use copy instead of add" in final_text
    ):
        mapped_rules.add("DL3020")

# Image versioning: Use explicit image tags.
    if "tagged with a specific version" in final_text:
        mapped_rules.add("DL3006")

# Determine final output.
    if mapped_rules:
        result = "\n".join(sorted(mapped_rules))
    else:
        result = "NO MAPPING FOUND"

    # Write the result to the output file.
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(result + "\n")

    return output_file


def execute_hadolint(file_path):
   
    BASE_DIR = pathlib.Path(__file__).resolve().parent
    zip_path = BASE_DIR / "dockerfiles.zip"
    
    findings = []

    # Read the mapping/results text file
    with open(file_path, "r", encoding="utf-8") as f:
        file_content = f.read().strip()

    # Determine whether to use all Hadolint rules or specific rules
    run_all_rules = file_content in (
        "NO DIFFERENCES FOUND",
        "NO MAPPING FOUND"
    )

    if run_all_rules:
        rules = set()
    else:
        # Extract rule IDs from the text file
        rules = {
            line.strip()
            for line in file_content.splitlines()
            if line.strip().startswith("DL")
        }

    # Open ZIP archive and keep it open while scanning
    with zipfile.ZipFile(zip_path, "r") as archive:

        dockerfiles = [
            name for name in archive.namelist()
            if name.startswith("dokcerfiles/")
            and name.lower().endswith(".dockerfile")
        ]

        print("Dockerfiles found:", len(dockerfiles))
        print("Rules being checked:", "All" if run_all_rules else rules)

        # Scan Dockerfiles
        for filename in dockerfiles[:10]:

            content = archive.read(filename).decode(
                "utf-8", errors="replace"
            )

            result = subprocess.run(
                [
                    "docker", "run", "--rm", "-i", "--entrypoint", "hadolint",
                    "hadolint/hadolint",
                    "-f", "json", "--no-fail", "-"
                ],
                input=content,
                capture_output=True,
                text=True,
                timeout=60
            )

            if result.returncode != 0:
                print(f"Error scanning {filename}: {result.stderr}")
                continue

            outputs = json.loads(result.stdout or "[]")

            for output in outputs:

                # Keep all findings or only selected rule IDs
                if run_all_rules or output["code"] in rules:

                    findings.append({
                        "FilePath": filename,
                        "DefaultSeverity": output["level"],
                        "RULEID": output["code"],
                        "COUNT": 1
                    })

    results_df = pd.DataFrame(
        findings,
        columns=["FilePath", "DefaultSeverity", "RULEID", "COUNT"]
    )

    print("Total findings collected:", len(findings))

    return results_df




def create_csv(results_df):
    output_file = "results.csv"
    results_df.to_csv(output_file, index=False)
    return output_file

#def test():
    zip_path = "dockerfiles.zip"

    with zipfile.ZipFile(zip_path, "r") as archive:

        all_files = archive.namelist()

        print("Total ZIP entries:", len(all_files))
        print("First 15 entries:")
        print(all_files[:15])

        dockerfiles = [
        name for name in all_files
        if name.lower().startswith("dokcerfiles/")
        and not name.endswith("/")
        and not name.startswith("__MACOSX/")
        ]

        print("Dockerfiles found:", len(dockerfiles))

        if dockerfiles:
            filename = dockerfiles[0]
            print("Testing:", filename)

            content = archive.read(filename).decode(
                "utf-8", errors="replace"
            )

            scan = subprocess.run(
                ["docker", "run", "--rm", "-i", "hadolint/hadolint",
     "hadolint", "-f", "json", "--no-fail", "-"],
                input=content,
                capture_output=True,
                text=True
            )

            print("Exit code:", scan.returncode)
            print("STDOUT:", scan.stdout[:2000])
            print("STDERR:", scan.stderr[:2000])
#default driver
def run_executor(file1, file2):
    lines1, lines2 = collect_txt_files(file1, file2)
    output_file = check_differences(lines1, lines2)
    results_df = execute_hadolint(output_file)
    output_csv = create_csv(results_df)
    return output_csv

if __name__ == "__main__":
    file1_path = "differences_names.txt"
    file2_path = "differences_requirements.txt"
    name_lines, req_lines = collect_txt_files(file1_path, file2_path)
    output_file = check_differences(name_lines, req_lines)
    print(f"Results written to {output_file}")
    with open(output_file, "r", encoding="utf-8") as f:
        print(f.read())
    results_df = execute_hadolint(output_file)
    output_csv = create_csv(results_df)
    print(f"CSV file written to {output_csv}")
    with open(output_csv, "r", encoding="utf-8") as f:
        print(f"CSV file content:\n{f.read()}")
    #test()
    


