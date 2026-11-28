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
    only_in_data1 = list(set(names1) - set(names2))
    only_in_data2 = list(set(names2) - set(names1))
    #create text file with the differences
    with open("differences_names.txt", "w") as f:
        f.write("Only in data1:\n")
        for name in sorted(only_in_data1):
            f.write(f"{name}\n")
        f.write("Only in data2:\n")
        for name in sorted(only_in_data2):
            f.write(f"{name}\n")
        f.flush()
    if not only_in_data1 and not only_in_data2: #if there are no differences
        with open("differences_names.txt", "w") as f:
            f.write("NO DIFFERENCES IN REGARDS TO ELEMENT NAMES\n")
    return "differences_names.txt"

#find differences in YAML files based on element requirements "requirements: [1, 2, 3]"
def compare_yaml_files_by_requirements(data1, data2):
    reqs1 = [req for value in data1.values() for req in value['requirements']]
    reqs2 = [req for value in data2.values() for req in value['requirements']]
    only_in_data1 = list(set(reqs1) - set(reqs2))
    only_in_data2 = list(set(reqs2) - set(reqs1))
    
    with open("differences_requirements.txt", "w") as f:
        f.write("Only in data1:\n")

        for req in sorted(only_in_data1):
            f.write(f"{req}\n")

        f.write("Only in data2:\n")

        for req in sorted(only_in_data2):
            f.write(f"{req}\n")
        f.flush()
    if only_in_data1 == only_in_data2:
        with open("differences_requirements.txt", "w") as f:
            f.write("NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS\n")
        return "differences_requirements.txt"
    return "differences_requirements.txt"

#default driver
def run_comparator(file1_path, file2_path):
    data1, data2 = collect_yaml_files(file1_path, file2_path)
    differences_by_names = compare_yaml_files_by_names(data1, data2)
    differences_by_requirements = compare_yaml_files_by_requirements(data1, data2)
    return differences_by_names, differences_by_requirements

#TESTING DRIVER
if __name__ == "__main__":

    BASE_DIR = Path(__file__).resolve().parent

    file1_path = BASE_DIR /"cis-r0-kdes.yaml"
    file2_path = BASE_DIR /"cis-r1-kdes.yaml"

    data1, data2 = collect_yaml_files(file1_path, file2_path)
    differences_by_names = compare_yaml_files_by_names(data1, data2)
    differences_by_requirements = compare_yaml_files_by_requirements(data1, data2)
    print(f"Differences by names: {differences_by_names}")
    print(f"Differences by requirements: {differences_by_requirements}")