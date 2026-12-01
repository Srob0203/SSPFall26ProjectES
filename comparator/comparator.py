from yaml import safe_load
from pathlib import Path
from string import punctuation

"""
Task-2: Comparator
"""

"""
Create a function that automatically takes the two YAML files as input from the Task-1.
Input:  Path -> Path of the YAML file that is being read from.
        Path -> Path of the YAML file that is being read from.
Output: Dictionary -> Mapping of each YAML file to the dictionary found in the file.

Takes in 2 YAML files and returns the content mapped.
"""
def collect_yaml_files(file1_path: Path, file2_path: Path) -> dict[str, dict[str, dict[str, str | list[str]]]]:
    with open(file1_path, 'r') as file1:
        data_from_file1 = safe_load(file1)

    with open(file2_path, 'r') as file2:
        data_from_file2 = safe_load(file2)

    for element in data_from_file1:
        data_from_file1[element]['requirements'] = sorted(data_from_file1[element]['requirements'])

    for element in data_from_file1:
        data_from_file2[element]['requirements'] = sorted(data_from_file2[element]['requirements'])

    return {
        str(file1_path).split("/")[-1]: data_from_file1,
        str(file2_path).split("/")[-1]: data_from_file2
    }

"""
Create a function that identifies differences in the two YAML files with respect to names of key data elements. Output of the function will be a TEXT file with the names of the elements that are different across the two YAML files as input. If there are no differences, then report 'NO DIFFERENCES IN REGARDS TO ELEMENT NAMES' in a TEXT file.
Input:  Dictionary -> Mapping of a YAML file to a dictionary mapping an element to a dictionary with the name and its requirments.
        String -> Folder in which the TXT files will be placed. Defaults to the current directory where main is called.
        String -> Name of the output file with the name differences. Defaults to differences_names.txt.
Output: None -> Creates a TXT file.

Takes in the content of the YAML files and finds all the names that are not the same.
"""
def compare_yaml_files_by_names(data_dictionary: dict[str, dict[str, dict[str, str | list[str]]]], output_folder: str = "", uniquef: str = "differences_names.txt") -> None:
    # Extract names and compare
    keys = list(sorted(data_dictionary.keys()))
    names1 = [value1['name'].lower().rstrip(punctuation) for value1 in data_dictionary[keys[0]].values()]
    names2 = [value2['name'].lower().rstrip(punctuation) for value2 in data_dictionary[keys[1]].values()]
    only_in_data1 = list(set(names1) - set(names2))
    only_in_data2 = list(set(names2) - set(names1))

    if output_folder:
        text_directory_name = Path(output_folder)
        text_directory_name.mkdir(parents=True, exist_ok=True)
        text_filename = text_directory_name / uniquef
    else:
        text_filename = uniquef

    # If there are no differences.
    if not only_in_data1 and not only_in_data2:
        with open(text_filename, "w") as emptyf:
            emptyf.write("NO DIFFERENCES IN REGARDS TO ELEMENT NAMES\n")
        return
    
    # Find unique names of each
    with open(text_filename, "w") as f:
        if only_in_data1:
            f.write(f"Only in {keys[0]}:\n")

            for name1 in only_in_data1:
                f.write(f"\n{name1}")

            f.write("\n\n")

        if only_in_data2:
            f.write(f"Only in {keys[1]}:\n")

            for name2 in only_in_data2:
                f.write(f"\n{name2}")

"""
Create a function that identifies differences in the two YAML files with respect to names of key data requirements. Output of the function will be a TEXT file with the names of the elements that are different across the two YAML files as input along with their requirements. The output should be dumped as a tuple, i.e., NAME,REQU. If there are no differences, then report 'NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS' in a TEXT file.
Input:  Dictionary -> Mapping of a YAML file to a dictionary mapping an element to a dictionary with the name and its requirments.
        String -> Folder in which the TXT files will be placed. Defaults to the current directory where main is called.
        String -> Name of the output file with the name differences. Defaults to differences_requirements.txt.
None: None -> Creates a TXT file.

Takes in the content of the YAML files and finds all the requirements that are different.
"""
def compare_yaml_files_by_requirements(dictionary_data: dict[str, dict[str, dict[str, str | list[str]]]], output_folder_name: str = "", unique_file: str = "differences_requirements.txt") -> None:
    dict_keys = list(sorted(dictionary_data.keys()))
    dict_1 = {}
    dict_2 = {}

    # Finds all the elements that have the same name
    for element_1, value_1 in dictionary_data[dict_keys[0]].items():
        dict_1[value_1['name'].lower().rstrip(punctuation)] = element_1

    for element_2, value_2 in dictionary_data[dict_keys[1]].items():
        dict_2[value_2['name'].lower().rstrip(punctuation)] = element_2

    common = list(set(list(dict_1.keys())) & set(list(dict_2.keys())))

    if output_folder_name:
        text_directory = Path(output_folder_name)
        text_directory.mkdir(parents=True, exist_ok=True)
        filename = text_directory / unique_file
    else:
        filename = unique_file

    # If there are no elements with the same name
    if not common:
        with open(filename, "w") as no_same_name:
            no_same_name.write("NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS")
        return

    differences_1 = []
    differences_2 = []

    # Find the differences in requirements of the same elements
    for element in common:
        reqs_1 = [req_1.lower().rstrip(punctuation) for req_1 in dictionary_data[dict_keys[0]][dict_1[element]]['requirements']]
        reqs_2 = [req_2.lower().rstrip(punctuation) for req_2 in dictionary_data[dict_keys[1]][dict_2[element]]['requirements']]
        only_in_1 = list(set(reqs_1) - set(reqs_2))
        only_in_2 = list(set(reqs_2) - set(reqs_1))

        if not only_in_1 and not only_in_2:
            continue

        differences_1.extend([(element, only_1) for only_1 in only_in_1])
        differences_2.extend([(element, only_2) for only_2 in only_in_2])

    # If there is no difference in requirements
    if not differences_1 and not differences_2:
        with open(filename, "w") as no_diff:
            no_diff.write("NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS")
        return

    differences_1 = sorted(differences_1)
    differences_2 = sorted(differences_2)

    # Find unique requirements of each
    with open(filename, "w") as file:
        if differences_1:
            file.write(f"Only in {dict_keys[0]}:\n(NAME, REQU)\n")

            for only1 in differences_1:
                file.write(f"\n{only1}")

            file.write("\n\n")

        if differences_2:
            file.write(f"Only in {dict_keys[1]}:\n(NAME, REQU)\n")

            for only2 in differences_2:
                file.write(f"\n{only2}")

def comparator() -> None:
    # Collect the content from YAML files
    content = collect_yaml_files(Path("cis-r0-kdes.yaml"), Path("cis-r1-kdes.yaml"))
    # Output differences in names
    compare_yaml_files_by_names(content)
    # Output differences in requirements
    compare_yaml_files_by_requirements(content)

text_file = Path("test_outputs/differences_names_test.txt")
text_file.unlink(missing_ok=True)
expected_name_difference = """Only in cis-Testr0-kdes.yaml:

docker socket

Only in cis-Testr1-kdes.yaml:

docker socket file"""
data_dict = {
    'cis-Testr0-kdes.yaml': {
        'element1': {
            'name': 'Docker Root Partition', 
            'requirements': [
                'Create a separate partition (logical volume) for storing Docker files.',
                'Ensure a separate partition for containers has been created'
            ]
        },
        'element2': {
            'name': 'Docker Daemon',
            'requirements': [
                'Only trusted users are allowed to control Docker.'
            ]
        },
        'element3': {
            'name': 'Docker socket',
            'requirements': [
                'The Docker socket file must be owned by root.The Docker socket file must have permissions set to 660.'
            ]
        }
    },
    'cis-Testr1-kdes.yaml': {
        'element1': {
            'name': 'Docker Root Partition',
            'requirements': [
                'Create a separate partition (logical volume) for storing Docker files.',
                'Ensure a separate partition for containers has been created'
            ]
        }, 
        'element2': {
            'name': 'Docker Daemon',
            'requirements': [
                'Only trusted users are allowed to control Docker.',
                'Remove any untrusted users from the docker group.',
                'The Docker daemon currently requires access to the Docker socket which is, by default, owned by the user root and the group docker.'
            ]
        }, 
        'element3': {
            'name': 'Docker socket file',
            'requirements': [
                'The Docker socket file must be owned by root.The Docker socket file must have permissions set to 660.'
            ]
        }
    }
}
compare_yaml_files_by_names(data_dict, output_folder="test_outputs", uniquef="differences_names_test.txt")
with open("test_outputs/differences_names_test.txt", "r") as name_file:
    actual_name_difference = name_file.read()