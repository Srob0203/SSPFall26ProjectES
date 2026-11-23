import yaml
from pathlib import Path
#function that takes in two YAML files as input

def collect_yaml_files(file1_path, file2_path):
    
    with open(file1_path, 'r') as file1:
        data1 = yaml.safe_load(file1)
    with open(file2_path, 'r') as file2:
        data2 = yaml.safe_load(file2)
    return data1, data2

def compare_yaml_files_by_names(data1, data2):
    #look for "name:" in both YAML files
    #extract each item after "name: "
    #data1 = {k: v for k, v in data1.items() if 'name:' in v}
    #data2 = {k: v for k, v in data2.items() if 'name:' in v}
    names1 = [value['name'] for value in data1.values()]
    names2 = [value['name'] for value in data2.values()]
    difference = list(set(names1) ^ set(names2))
    #create text file with the differences
    with open("differences_names.txt", "w") as f:
        f.write("Only in data1:\n")
        for name in difference:
            if name in names1:
                f.write(f"{name} (only in data1)\n")
            elif name in names2:
                f.write(f"{name} (only in data2)\n")
        if not difference: #if difference is empty
            with open("differences_names.txt", "w") as f:
                f.write("NO DIFFERENCES IN REGARDS TO ELEMENT NAMES\n")
        return "differences_names.txt"
    return "differences_names.txt"

#find differences in YAML files based on element requirements "requirements: [1, 2, 3]"
def compare_yaml_files_by_requirements(data1, data2):
    reqs1 = [req for value in data1.values() for req in value['requirements']]
    reqs2 = [req for value in data2.values() for req in value['requirements']]
    difference = list(set(reqs1) ^ set(reqs2))
    only_in_data1 = [req for req in difference if req in reqs1]
    only_in_data2 = [req for req in difference if req in reqs2]
    with open("differences_requirements.txt", "w") as f:
        f.write("Only in data1:\n")
        for req in only_in_data1:
            f.write(f"{req}\n")
        f.write("Only in data2:\n")
        for req in only_in_data2:
            f.write(f"{req}\n")
    if only_in_data1 == only_in_data2:
        with open("differences_requirements.txt", "w") as f:
            f.write("NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS\n")
        return "differences_requirements.txt"
    return "differences_requirements.txt"

#TESTING DRIVER
if __name__ == "__main__":

    BASE_DIR = Path(__file__).resolve().parent

    file1_path = BASE_DIR /"one.yaml"
    file2_path = BASE_DIR /"two.yaml"

    data1, data2 = collect_yaml_files(file1_path, file2_path)
    differences_by_names = compare_yaml_files_by_names(data1, data2)
    differences_by_requirements = compare_yaml_files_by_requirements(data1, data2)
    print(f"Differences by names: {differences_by_names}")
    print(f"Differences by requirements: {differences_by_requirements}")