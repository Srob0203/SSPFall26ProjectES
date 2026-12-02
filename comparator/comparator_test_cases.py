from unittest import TestCase, TestLoader, TextTestRunner
from comparator.comparator import collect_yaml_files, compare_yaml_files_by_names, compare_yaml_files_by_requirements
from yaml import safe_dump
from pathlib import Path

"""
The expected ditionary based on the test yaml files.
"""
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

"""
Testset for Task-2: Comparator
"""
class ComparatorTestCases(TestCase):
    def test_collect_yaml_files(self):
        data1 = {
            'element1': {
                'name': 'Docker Root Partition',
                'requirements': [
                    'Ensure a separate partition for containers has been created',
                    'Create a separate partition (logical volume) for storing Docker files.'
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
                    'The Docker socket file must be owned by root.'
                    'The Docker socket file must have permissions set to 660.'
                ]
            }
        }

        data2 = {
            'element1': {
                'name': 'Docker Root Partition',
                'requirements': [
                    'Ensure a separate partition for containers has been created',
                    'Create a separate partition (logical volume) for storing Docker files.'
                ]
            },
            'element2': {
                'name': 'Docker Daemon',
                'requirements': [
                    'Only trusted users are allowed to control Docker.',
                    'The Docker daemon currently requires access to the Docker socket which is, by default, owned by the user root and the group docker.',
                    'Remove any untrusted users from the docker group.'
                ]
            },
            'element3': {
                'name': 'Docker socket file',
                'requirements': [
                    'The Docker socket file must be owned by root.'
                    'The Docker socket file must have permissions set to 660.'
                ]
            }
        }
        test_outputs_maker = Path.cwd() / "test_outputs"
        test_outputs_maker.mkdir(parents=True, exist_ok=True)

        with open(test_outputs_maker / "cis-Testr0-kdes.yaml", "w", encoding="utf-8") as yaml_file1:
            for element in data1:
                data1[element]['requirements'] = sorted(data1[element]['requirements'])
            safe_dump(data1, yaml_file1, sort_keys=True, allow_unicode=True, indent=4)

        with open(test_outputs_maker / "cis-Testr1-kdes.yaml", "w", encoding="utf-8") as yaml_file2:
            for element in data1:
                data1[element]['requirements'] = sorted(data1[element]['requirements'])
            safe_dump(data2, yaml_file2, sort_keys=True, allow_unicode=True, indent=4)

        self.assertEqual(collect_yaml_files(test_outputs_maker / "cis-Testr0-kdes.yaml", test_outputs_maker / "cis-Testr1-kdes.yaml"), data_dict)
        
    def test_compare_yaml_files_by_names(self):
        text_file = Path.cwd() / "test_outputs/differences_names_test.txt"
        text_file.unlink(missing_ok=True)
        expected_name_difference = """Only in cis-Testr0-kdes.yaml:

docker socket

Only in cis-Testr1-kdes.yaml:

docker socket file"""
        compare_yaml_files_by_names(data_dict, output_folder=Path.cwd() / "test_outputs", uniquef="differences_names_test.txt")
        with open(Path.cwd() / "test_outputs/differences_names_test.txt", "r") as name_file:
            actual_name_difference = name_file.read()
        self.assertEqual(actual_name_difference, expected_name_difference)

    def test_compare_yaml_files_by_requirements(self):
        text_file = Path.cwd() / "test_outputs/differences_requirements_test.txt"
        text_file.unlink(missing_ok=True)
        expected_requirement_difference = """Only in cis-Testr1-kdes.yaml:
(NAME, REQU)

('docker daemon', 'remove any untrusted users from the docker group')
('docker daemon', 'the docker daemon currently requires access to the docker socket which is, by default, owned by the user root and the group docker')"""
        compare_yaml_files_by_requirements(data_dict, output_folder_name=Path.cwd() / "test_outputs", unique_file="differences_requirements_test.txt")
        with open(Path.cwd() / "test_outputs/differences_requirements_test.txt", "r") as rquirement_file:
            actual_requirement_difference = rquirement_file.read()
        self.assertEqual(actual_requirement_difference, expected_requirement_difference)

def comparator_test():
    suite = TestLoader().loadTestsFromTestCase(ComparatorTestCases)
    TextTestRunner(verbosity=2).run(suite)