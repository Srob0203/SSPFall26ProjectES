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
                'The Docker socket file must be owned by root.The Docker socket file must have permissions set to 660.'
            ]
        }
    },
    'cis-Testr1-kdes.yaml': {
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

        with open("test_outputs\\cis-Testr0-kdes.yaml", "w", encoding="utf-8") as yaml_file1:
            safe_dump(data1, yaml_file1, sort_keys=False, allow_unicode=True, indent=4)

        with open("test_outputs\\cis-Testr1-kdes.yaml", "w", encoding="utf-8") as yaml_file2:
            safe_dump(data2, yaml_file2, sort_keys=False, allow_unicode=True, indent=4)

        self.assertEqual(collect_yaml_files("test_outputs\\cis-Testr0-kdes.yaml", "test_outputs\\cis-Testr1-kdes.yaml"), data_dict)
        
    def test_compare_yaml_files_by_names(self):
        text_file = Path("test_outputs\\differences_names_test.txt")
        text_file.unlink(missing_ok=True)
        compare_yaml_files_by_names(data_dict, output_folder="test_outputs", uniquef="differences_names_test.txt")
        self.assertTrue(Path("test_outputs\\differences_names_test.txt").is_file(), "differences_names_test.txt was not created")

    def test_compare_yaml_files_by_requirements(self):
        text_file = Path("test_outputs\\differences_requirements_test.txt")
        text_file.unlink(missing_ok=True)
        compare_yaml_files_by_requirements(data_dict, output_folder_name="test_outputs", unique_file="differences_requirements_test.txt")
        self.assertTrue(Path("test_outputs\\differences_requirements_test.txt").is_file(), "differences_requirements_test.txt was not created")

def comparator_test():
    suite = TestLoader().loadTestsFromTestCase(ComparatorTestCases)
    TextTestRunner(verbosity=2).run(suite)