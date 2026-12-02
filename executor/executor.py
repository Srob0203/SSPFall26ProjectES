from subprocess import run
from pandas import DataFrame
from zipfile import ZipFile
from json import loads
from re import sub, search, IGNORECASE
from pathlib import Path

"""
Task-3: Executor
"""

"""
Create a function that automatically takes the two TEXT files as input from Task-2
Input:  Path -> Path of a TXT file that is being read
        Path -> Path of a TXT file that is being read
Output: Tuple -> Both input files are split by lines and added to a list

Takes in 2 TXT files and returns their contents
"""
def collect_txt_files(file1_path: Path, file2_path: Path) -> tuple[list[str], list[str]]:
    with open(file1_path, 'r') as file1:
        lines_name = [sub(r"\n", "", line.strip()) for line in file1.readlines() if sub(r"\n", "", line.strip())]

    with open(file2_path, 'r') as file2:
        lines_req = [sub(r"\n", "", line.strip()) for line in file2.readlines() if sub(r"\n", "", line.strip())]

    return lines_name, lines_req

"""
Create a function that automatically determines if the two TEXT files showcase a difference in data elements and their requirements. If there is at least one difference, then the output of the function is going to be the rules available as part of Hadolint that map to these differences. Map only CIS rules that relate to Dockerfiles. If there are no differences, then just report 'NO DIFFERENCES FOUND' in a TEXT file. If there are differences found but none of the rules map to the identified differences, then just report "NO MAPPING FOUND" in a TEXT file. The output is going to be a TEXT file with three possible content:
NO DIFFERENCES FOUND or
NO MAPPING FOUND or
the rules of Hadolint that map to the identified differences.
Input:  List -> Content from differences_names.txt as a list
        List -> Content from differences_requirements.txt as a list
        String -> Folder in which the TXT files will be placed. Defaults to the current directory where main is called.
        String -> Name of the output file with the name differences. Defaults to results.txt.
Output: None -> Creates a TXT file named results

Takes in the content from differences_names.txt and differences_requirements.tx and outputs all the rules from Hadolint to execute
"""
def check_differences(name_lines: list[str], req_lines: list[str], output_folder_name: str = "", unique_file: str = "results.txt") -> None:
    if output_folder_name:
        text_directory = Path(output_folder_name)
        text_directory.mkdir(parents=True, exist_ok=True)
        output_file = text_directory / unique_file
    else:
        output_file = unique_file
    
    # Check whether both reports indicate no differences.
    if "".join(name_lines).strip() == "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES" and "".join(req_lines).strip() == "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS":
        result = "NO DIFFERENCES FOUND"

        with open(output_file, "w", encoding="utf-8") as no_difference_file:
            no_difference_file.write(result)

        return

    # Combine the report contents, excluding section headings.
    else:
        entries = []

        for line in name_lines + req_lines:
            if line.strip() and not line.strip().lower().startswith("only in ") and line.strip().lower() != "(name, requ)":
                entries.append(sub(r"\n", "", line.strip()))

    hadolint_rules = {
        "DL3000": {
            "description": "Use absolute WORKDIR.",
            "patterns": [
                r"\bWORKDIR\b",
                r"absolute (?:working )?directory",
                r"working directory"
            ]
        },

        "DL3001": {
            "description": "Command does not make sense in a container.",
            "patterns": [
                r"\b(?:shutdown|service|mount|ifconfig|kill)\b",
                r"host[- ]bound command",
                r"interactive utility"
            ]
        },

        "DL3002": {
            "description": "Last user should not be root.",
            "patterns": [
                r"\bUSER\s+root\b",
                r"\blast user\b.{0,100}\broot\b",
                r"run(?:ning)? as root",
                r"non[- ]root user",
                r"unprivileged user",
                r"least privilege",
                r"root user"
            ]
        },

        "DL3003": {
            "description": "Use absolute paths, or use WORKDIR to switch to a directory.",
            "patterns": [
                r"\bcd\b",
                r"absolute path",
                r"working directory"
            ]
        },

        "DL3004": {
            "description": "Do not use sudo.",
            "patterns": [
                r"\bsudo\b",
                r"privilege escalation"
            ]
        },

        "DL3005": {
            "description": "Do not use apt-get dist-upgrade.",
            "patterns": [
                r"\bapt-get dist-upgrade\b",
                r"dist[- ]upgrade",
                r"blanket package upgrade"
            ]
        },

        "DL3006": {
            "description": "Always tag the version of an image explicitly.",
            "patterns": [
                r"\bFROM\b.{0,100}\b(?:tag|version)\b",
                r"base image version",
                r"image tag",
                r"explicit image version"
            ]
        },

        "DL3007": {
            "description": "Avoid using the latest image tag.",
            "patterns": [
                r"\bFROM\b.{0,100}\blatest\b",
                r"\blatest\b",
                r"mutable image tag",
                r"floating image tag"
            ]
        },

        "DL3008": {
            "description": "Pin versions in apt-get install.",
            "patterns": [
                r"apt-get.{0,200}install.{0,200}(?:version|pin)",
                r"apt-get.{0,200}(?:version|pin).{0,200}install",
                r"\bapt-get install\b",
                r"apt package version",
                r"package version pinning",
                r"pinned package version"
            ]
        },

        "DL3009": {
            "description": "Delete the apt-get lists after installing something.",
            "patterns": [
                r"apt-get.{0,200}(?:cache|cached|lists|update)",
                r"(?:remove|delete|clean).{0,100}apt-get.{0,100}(?:lists|cache)",
                r"/var/lib/apt/lists",
                r"apt[- ]get cache",
                r"apt[- ]get lists",
                r"package cache cleanup"
            ]
        },

        "DL3010": {
            "description": "Use ADD for extracting archives into an image.",
            "patterns": [
                r"archive extraction",
                r"tar archive",
                r"\bADD\b"
            ]
        },

        "DL3011": {
            "description": "Valid UNIX ports range from 0 to 65535.",
            "patterns": [
                r"\bEXPOSE\b",
                r"exposed port",
                r"container port",
                r"port range"
            ]
        },

        "DL3012": {
            "description": "Multiple HEALTHCHECK instructions.",
            "patterns": [
                r"\bHEALTHCHECK\b",
                r"container health check",
                r"health monitoring"
            ]
        },

        "DL3013": {
            "description": "Pin versions in pip.",
            "patterns": [
                r"pip.{0,150}install.{0,150}(?:version|pin)",
                r"\bpip install\b",
                r"pip package version",
                r"python package version pinning"
            ]
        },

        "DL3014": {
            "description": "Use the -y switch.",
            "patterns": [
                r"apt-get install",
                r"automatic confirmation",
                r"non-interactive package installation"
            ]
        },

        "DL3015": {
            "description": "Avoid additional packages by specifying --no-install-recommends.",
            "patterns": [
                r"--no-install-recommends",
                r"unnecessary packages",
                r"recommended packages"
            ]
        },

        "DL3016": {
            "description": "Pin versions in npm.",
            "patterns": [
                r"npm.{0,150}install.{0,150}(?:version|pin)",
                r"\bnpm install\b",
                r"npm package version",
                r"node package version pinning"
            ]
        },

        "DL3017": {
            "description": "Do not use apk upgrade.",
            "patterns": [
                r"\bapk upgrade\b",
                r"blanket package upgrade"
            ]
        },

        "DL3018": {
            "description": "Pin versions in apk add.",
            "patterns": [
                r"apk.{0,150}add.{0,150}(?:version|pin)",
                r"\bapk add\b",
                r"apk package version",
                r"alpine package version pinning"
            ]
        },

        "DL3019": {
            "description": "Use --no-cache with apk.",
            "patterns": [
                r"apk.{0,150}(?:cache|cached|--no-cache)",
                r"--no-cache",
                r"/var/cache/apk",
                r"apk cache"
            ]
        },

        "DL3020": {
            "description": "Use COPY instead of ADD for files and folders.",
            "patterns": [
                r"\bADD\b",
                r"\bCOPY\b",
                r"copy files into container"
            ]
        },

        "DL3021": {
            "description": "COPY with more than 2 arguments requires the last argument to end with /.",
            "patterns": [
                r"\bCOPY\b",
                r"copy destination",
                r"directory destination"
            ]
        },

        "DL3022": {
            "description": "COPY --from should reference a previously defined FROM alias.",
            "patterns": [
                r"COPY\s+--from",
                r"multi[- ]stage build",
                r"build stage alias"
            ]
        },

        "DL3023": {
            "description": "COPY --from cannot reference its own FROM alias.",
            "patterns": [
                r"COPY\s+--from",
                r"multi[- ]stage build"
            ]
        },

        "DL3024": {
            "description": "FROM aliases (stage names) must be unique.",
            "patterns": [
                r"\bFROM\b.*\bAS\b",
                r"stage alias",
                r"duplicate build stage"
            ]
        },

        "DL3025": {
            "description": "Use JSON notation for CMD and ENTRYPOINT arguments.",
            "patterns": [
                r"\b(?:CMD|ENTRYPOINT)\b.{0,150}(?:json|exec form|shell form)",
                r"\bCMD\b",
                r"\bENTRYPOINT\b",
                r"signal handling",
                r"exec form"
            ]
        },

        "DL3026": {
            "description": "Use only an allowed registry in the FROM image.",
            "patterns": [
                r"trusted image",
                r"trusted registry",
                r"container image source",
                r"image registry"
            ]
        },

        "DL3027": {
            "description": "Do not use apt; use apt-get or apt-cache instead.",
            "patterns": [
                r"\bapt\b.{0,100}(?:apt-get|apt-cache)",
                r"\bapt install\b",
                r"\bapt update\b",
                r"apt-get"
            ]
        },

        "DL3028": {
            "description": "Pin versions in gem install.",
            "patterns": [
                r"gem.{0,150}install.{0,150}(?:version|pin)",
                r"\bgem install\b",
                r"ruby package version",
                r"gem version pinning"
            ]
        },

        "DL3029": {
            "description": "Do not use --platform= with FROM.",
            "patterns": [
                r"--platform",
                r"container image platform",
                r"multi-platform image"
            ]
        },

        "DL3030": {
            "description": "Use the -y switch to avoid manual input yum install.",
            "patterns": [
                r"\byum install\b",
                r"non-interactive package installation"
            ]
        },

        "DL3031": {
            "description": "Do not use yum update.",
            "patterns": [
                r"\byum update\b",
                r"blanket package upgrade"
            ]
        },

        "DL3032": {
            "description": "Use yum clean all after yum commands.",
            "patterns": [
                r"yum.{0,150}(?:clean|cache|cached|update)",
                r"(?:remove|delete|clean).{0,100}yum.{0,100}(?:cache|metadata)",
                r"\byum clean\b",
                r"yum cache",
                r"package cache cleanup"
            ]
        },

        "DL3033": {
            "description": "Specify a version with yum install.",
            "patterns": [
                r"yum.{0,150}install.{0,150}(?:version|pin)",
                r"\byum install\b",
                r"yum package version",
                r"package version pinning"
            ]
        },

        "DL3034": {
            "description": "Non-interactive switch missing from zypper command.",
            "patterns": [
                r"\bzypper install\b",
                r"non-interactive package installation"
            ]
        },

        "DL3035": {
            "description": "Do not use zypper dist-upgrade.",
            "patterns": [
                r"zypper.{0,100}dist-upgrade",
                r"\bzypper update\b",
                r"\bzypper dist-upgrade\b",
                r"blanket package upgrade"
            ]
        },

        "DL3036": {
            "description": "Use zypper clean after zypper commands.",
            "patterns": [
                r"zypper.{0,150}(?:clean|cache|cached)",
                r"\bzypper clean\b",
                r"zypper cache",
                r"package cache cleanup"
            ]
        },

        "DL3037": {
            "description": "Specify a version with zypper install.",
            "patterns": [
                r"zypper.{0,150}install.{0,150}(?:version|pin)",
                r"\bzypper install\b",
                r"zypper package version",
                r"package version pinning"
            ]
        },

        "DL3038": {
            "description": "Use the -y switch to avoid manual input dnf install.",
            "patterns": [
                r"\bdnf install\b",
                r"non-interactive package installation"
            ]
        },

        "DL3039": {
            "description": "Do not use dnf update.",
            "patterns": [
                r"\bdnf update\b",
                r"blanket package upgrade"
            ]
        },

        "DL3040": {
            "description": "Use dnf clean all after dnf commands.",
            "patterns": [
                r"dnf.{0,150}(?:clean|cache|cached)",
                r"\bdnf clean\b",
                r"dnf cache",
                r"package cache cleanup"
            ]
        },

        "DL3041": {
            "description": "Specify a version with dnf install.",
            "patterns": [
                r"dnf.{0,150}install.{0,150}(?:version|pin)",
                r"\bdnf install\b",
                r"dnf package version",
                r"package version pinning"
            ]
        },

        "DL3042": {
            "description": "Avoid the pip cache directory.",
            "patterns": [
                r"pip.{0,150}(?:cache|cached|no-cache-dir)",
                r"\bpip install\b",
                r"--no-cache-dir",
                r"pip cache"
            ]
        },

        "DL3043": {
            "description": "ONBUILD, FROM or MAINTAINER triggered from within ONBUILD instruction.",
            "patterns": [
                r"\bONBUILD\b",
                r"triggered build instruction"
            ]
        },

        "DL3044": {
            "description": "Do not refer to an environment variable within the same ENV statement where it is defined.",
            "patterns": [
                r"\bENV\b",
                r"environment variable",
                r"environment variable expansion"
            ]
        },

        "DL3045": {
            "description": "COPY to a relative destination without WORKDIR set.",
            "patterns": [
                r"\bCOPY\b",
                r"relative destination",
                r"working directory"
            ]
        },

        "DL3046": {
            "description": "useradd without flag -l and high UID will result in excessively large Image.",
            "patterns": [
                r"\buseradd\b",
                r"UID",
                r"user creation",
                r"lastlog",
                r"faillog"
            ]
        },

        "DL3047": {
            "description": "Use wget --progress to avoid excessively bloated build logs.",
            "patterns": [
                r"\bwget\b",
                r"download progress",
                r"build logs"
            ]
        },

        "DL3048": {
            "description": "Invalid Label Key.",
            "patterns": [
                r"\bLABEL\b",
                r"label key"
            ]
        },

        "DL3049": {
            "description": "Label is missing.",
            "patterns": [
                r"\bLABEL\b",
                r"required label",
                r"image metadata"
            ]
        },

        "DL3050": {
            "description": "Superfluous labels present.",
            "patterns": [
                r"\bLABEL\b",
                r"unnecessary label",
                r"image metadata"
            ]
        },

        "DL3051": {
            "description": "Label is empty.",
            "patterns": [
                r"\bLABEL\b",
                r"empty label"
            ]
        },

        "DL3052": {
            "description": "Label is not a valid URL.",
            "patterns": [
                r"\bLABEL\b",
                r"label URL",
                r"image metadata URL"
            ]
        },

        "DL3053": {
            "description": "Label is not a valid time format.",
            "patterns": [
                r"\bLABEL\b",
                r"RFC3339",
                r"creation timestamp"
            ]
        },

        "DL3054": {
            "description": "Label is not a valid SPDX license identifier.",
            "patterns": [
                r"\bLABEL\b",
                r"SPDX",
                r"license identifier"
            ]
        },

        "DL3055": {
            "description": "Label is not a valid git hash.",
            "patterns": [
                r"\bLABEL\b",
                r"git hash",
                r"source control identifier"
            ]
        },

        "DL3056": {
            "description": "Label does not conform to semantic versioning.",
            "patterns": [
                r"\bLABEL\b",
                r"semantic version",
                r"image version"
            ]
        },

        "DL3057": {
            "description": "HEALTHCHECK instruction missing.",
            "patterns": [
                r"\bHEALTHCHECK\b",
                r"health check",
                r"container health monitoring"
            ]
        },

        "DL3058": {
            "description": "Label is not a valid email format.",
            "patterns": [
                r"\bLABEL\b",
                r"email address",
                r"maintainer email"
            ]
        },

        "DL3059": {
            "description": "Multiple consecutive RUN instructions. Consider consolidation.",
            "patterns": [
                r"\bRUN\b",
                r"image layers",
                r"layer consolidation",
                r"package cache cleanup"
            ]
        },

        "DL3060": {
            "description": "yarn cache clean missing after yarn install was run.",
            "patterns": [
                r"\byarn install\b",
                r"\byarn cache clean\b",
                r"yarn cache",
                r"package manager cache cleanup",
                r"remove cached packages",
                r"reduce image size"
            ]
        },

        "DL3061": {
            "description": "Invalid instruction order. Dockerfile must begin with FROM, ARG or comment.",
            "patterns": [
                r"Dockerfile instruction order",
                r"Dockerfile must begin with",
                r"\bFROM\b",
                r"\bARG\b",
                r"first Dockerfile instruction",
                r"initial Dockerfile instruction"
            ]
        },

        "DL3062": {
            "description": "Pin versions in go install.",
            "patterns": [
                r"go.{0,150}install.{0,150}(?:version|pin)",
                r"\bgo install\b",
                r"\bgo get\b",
                r"\bgo run\b",
                r"Go dependency version",
                r"Go module version",
                r"pin(?:ning)? (?:the )?versions? of dependencies",
                r"unpinned dependencies",
                r"reproducible builds"
            ]
        },

        "DL3063": {
            "description": "Stage name should not be a reserved word.",
            "patterns": [
                r"\bFROM\b.*\bAS\b",
                r"reserved (?:build )?stage name",
                r"stage name",
                r"build stage alias",
                r"\bscratch\b",
                r"\bcontext\b"
            ]
        },

        "DL3064": {
            "description": "Do not use potentially sensitive data in ARG or ENV.",
            "patterns": [
                r"\b(?:ARG|ENV)\b.{0,150}(?:password|secret|credential|token)",
                r"\bARG\b",
                r"\bENV\b",
                r"secret(?:s)?",
                r"sensitive data",
                r"credentials",
                r"access key",
                r"API key",
                r"password",
                r"private key",
                r"build secret",
                r"secret mount",
                r"persist(?:ed|ence)? .*image"
            ]
        },

        "DL3065": {
            "description": "Setting FROM --platform to predefined $TARGETPLATFORM is redundant.",
            "patterns": [
                r"\bFROM\b.*--platform",
                r"--platform=\$TARGETPLATFORM",
                r"\$TARGETPLATFORM",
                r"target platform",
                r"redundant platform setting",
                r"default platform behavior"
            ]
        },

        "DL3066": {
            "description": "Non-numeric user-id may not be resolvable by host system.",
            "patterns": [
                r"\bUSER\b",
                r"numeric UID",
                r"numeric user(?:-)?id",
                r"non[- ]numeric user",
                r"symbolic username",
                r"runAsNonRoot",
                r"non[- ]root execution",
                r"container user identity"
            ]
        },

        "DL3067": {
            "description": "Do not copy an entire filesystem from another stage.",
            "patterns": [
                r"\bCOPY\s+--from\b",
                r"copy(?:ing)? an entire filesystem",
                r"copy(?:ing)? the entire image",
                r"copy only the needed paths",
                r"multi[- ]stage build",
                r"unnecessary files",
                r"reduce image size",
                r"reuse existing layers"
            ]
        },

        "DL4000": {
            "description": "MAINTAINER is deprecated.",
            "patterns": [
                r"\bMAINTAINER\b",
                r"deprecated maintainer instruction",
                r"maintainer metadata",
                r"OCI labels",
                r"org\.opencontainers\.image\.authors"
            ]
        },

        "DL4001": {
            "description": "Either use Wget or Curl but not both.",
            "patterns": [
                r"\bwget\b",
                r"\bcurl\b",
                r"download utility",
                r"multiple download tools",
                r"redundant download utilities"
            ]
        },

        "DL4003": {
            "description": "Multiple CMD instructions found.",
            "patterns": [
                r"\bCMD\b",
                r"multiple CMD instructions",
                r"only the last CMD",
                r"command instruction"
            ]
        },

        "DL4004": {
            "description": "Multiple ENTRYPOINT instructions found.",
            "patterns": [
                r"\bENTRYPOINT\b",
                r"multiple ENTRYPOINT instructions",
                r"only the last ENTRYPOINT",
                r"container entry point"
            ]
        },

        "DL4005": {
            "description": "Use SHELL to change the default shell.",
            "patterns": [
                r"\bSHELL\b",
                r"default shell",
                r"change the shell",
                r"overwrite /bin/sh",
                r"/bin/bash",
                r"/bin/ash"
            ]
        },

        "DL4006": {
            "description": "Set the SHELL option -o pipefail before RUN with a pipe in.",
            "patterns": [
                r"\bSHELL\b",
                r"\bRUN\b.*\|",
                r"pipefail",
                r"shell pipeline",
                r"pipeline exit code",
                r"command pipeline failure",
                r"set -o pipefail"
            ]
        }
    }

    mapped_rules = set()

    for entry in entries:
        for rule_code, rule_data in hadolint_rules.items():
            if any(search(pattern, entry, flags=IGNORECASE) for pattern in rule_data["patterns"]):
                mapped_rules.add(rule_code)

    if mapped_rules:
        result = "\n".join(sorted(mapped_rules))
    else:
        result = "NO MAPPING FOUND"

    # Write the result to the output file.
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(result)

"""
Create a function that executes the Hadolint tool from the command line on dockerfiles.zip based on the content of the TEXT file. If the TEXT file only contains NO DIFFERENCES FOUND or NO MAPPING FOUND then run the Hadolint tool with all rules available. Otherwise, run the tool only on the rules that are in the TEXT file. The output of this function will be a pandas dataframe object with the scan results from the tool.
Input:  Integer -> number of files that will be executed in dockerfiles.zip. Defaults to 100
        String -> Name of the ZIP file to execute Hadolint tool. Defaults to "dockerfiles.zip"
        String -> Name of the TXT file to read the mapping from. Defaults to "results.txt"
Output: DataFrame -> Table showing the file, the default severity, the rule ID, and the count

Takes in the Hadolint rules found in results.txt and executes it for the specified number of Dockerfiles in dockerfiles.zip, outputting a table with the results
"""
def execute_hadolint(number_of_files: int, zip_path: str, result_read: str = "results.txt") -> DataFrame:
    findings = []

    # Read the mapping/results text file
    with open(result_read, "r", encoding="utf-8") as f:
        file_content = f.read().strip()

    # Determine whether to use all Hadolint rules or specific rules
    run_all_rules = file_content in ("NO DIFFERENCES FOUND", "NO MAPPING FOUND")

    if run_all_rules:
        rules = set()

    # Extract rule IDs from the text file
    else:
        rules = {
            rule_line.strip()
            for rule_line in file_content.splitlines()
            if rule_line.strip().startswith("DL")
        }

    # Open ZIP archive and keep it open while scanning
    with ZipFile(zip_path, "r") as archive:
        dockerfiles = [
            name for name in archive.namelist()
            if name.startswith("dokcerfiles/")
            and name.lower().endswith(".dockerfile")
        ]
        print("Rules being checked:", "All" if run_all_rules else rules)

        # Scan Dockerfiles
        if number_of_files < 0:
            number_of_files = len(dockerfiles)
        for filename in dockerfiles[:number_of_files]:
            content = archive.read(filename).decode("utf-8", errors="replace")
            command = run(
                [
                    "docker", "run", "--rm", "-i", "--entrypoint", "hadolint",
                    "hadolint/hadolint",
                    "-f", "json", "--no-fail", "-"
                ],
                input=content,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=60
            )

            if command.returncode != 0:
                print(f"Error scanning {filename}: {command.stderr}")
                continue

            outputs = loads(command.stdout or "[]")

            # Keep all findings or only selected rule IDs
            for output in outputs:
                if run_all_rules or output["code"] in rules:
                    findings.append({
                        "FilePath": filename,
                        "DefaultSeverity": output["level"],
                        "RULEID": output["code"],
                        "COUNT": 1
                    })

    return DataFrame(findings, columns=["FilePath", "DefaultSeverity", "RULEID", "COUNT"])

"""
Create a function that generates a comma separated value (CSV) file with the following headers: FilePath, DefaultSeverity, RULEID, COUNT. The output of the function will be a CSV file with these four headers. The data for these fields will come from the function you created above.
Input:  DataFrame -> Table with the results from execute_hadolint
        String -> Name of the output CSV file. Defaults to results.csv
        String -> Folder in which the CSV file will be placed. Defaults to the current directory where main is called.
Output: None -> Creates a CSV file with the results under results.csv

Takes in the executed output from hadolint based on the rules and outputs a table in a CSV table.
"""
def create_csv(datframe_result: DataFrame, uniquef: str, output_folder: str = "") -> None:
    if output_folder:
        dir_name = Path(output_folder)
        dir_name.mkdir(parents=True, exist_ok=True)
        text_filename = dir_name / (uniquef + ".csv")
    else:
        text_filename = uniquef + ".csv"
    datframe_result.to_csv(text_filename, index=False)

def executor(zip_file_path: str, zip_number: int, output_file_csv_name: str):
    # Find all the differences based on names and requirements
    runner_dir = Path.cwd()
    name_lines, req_lines = collect_txt_files(runner_dir / "differences_names.txt", runner_dir / "differences_requirements.txt")
    # Find the Docker rules based on the differences
    check_differences(name_lines, req_lines, output_folder_name=str(runner_dir))
    # Execute the rules and save the results
    results_df = execute_hadolint(zip_number, str(Path(zip_file_path).resolve()), result_read=str(runner_dir / "results.txt"))
    # Output the results into a CSV file
    create_csv(results_df, output_file_csv_name, output_folder=str(runner_dir))