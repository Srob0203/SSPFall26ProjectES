from executor.executor import collect_txt_files, check_differences, execute_hadolint, create_csv
from unittest import TestCase, TestLoader, TextTestRunner
from pandas import DataFrame
from pandas.testing import assert_frame_equal
from pathlib import Path

"""
The expected list from the lines and the expected DataFrame from dockerfiles_test.zip
"""
expected_result1 = ["Only in cis-Testr0-kdes.yaml:", "docker socket", "Only in cis-Testr1-kdes.yaml:", "docker socket file"]
expected_result2 = ["Only in cis-Testr1-kdes.yaml:", "(NAME, REQU)", "('docker daemon', 'remove any untrusted users from the docker group')", "('docker daemon', 'the docker daemon currently requires access to the docker socket which is, by default, owned by the user root and the group docker')"]
data = DataFrame({
    "FilePath": [
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile",
        "dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile"
    ],
    "DefaultSeverity": ["info", "info", "info", "info", "error", "error", "error", "error", "info", "info", "info", "info", "info"],
    "RULEID": ["DL3009", "DL3059", "DL3059", "DL3059", "DL3020", "DL3020", "DL3020", "DL3020", "DL3059", "DL3059", "DL3059", "DL3059", "DL3059"],
    "COUNT": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
})

"""
Testset for Task-3: Executor
"""
class ExecutorTestCases(TestCase):
    def test_collect_txt_files(self):
        content1 = f"""Only in cis-Testr0-kdes.yaml:

docker socket

Only in cis-Testr1-kdes.yaml:

docker socket file"""
        content2 = f"""Only in cis-Testr1-kdes.yaml:
(NAME, REQU)

('docker daemon', 'remove any untrusted users from the docker group')
('docker daemon', 'the docker daemon currently requires access to the docker socket which is, by default, owned by the user root and the group docker')
"""
        test_outputs = Path.cwd() / "test_outputs"
        test_outputs.mkdir(parents=True, exist_ok=True)
        
        with open(test_outputs / "differences_test_names.txt", "w") as file:
            file.write(content1)

        with open(test_outputs / "differences_test_requirements.txt", "w") as f:
            f.write(content2)

        result = collect_txt_files(test_outputs / "differences_test_names.txt", test_outputs / "differences_test_requirements.txt")
        self.assertEqual(result, (expected_result1, expected_result2))

    def test_check_differences(self):
        text_file = Path.cwd() / "test_outputs/results_test.txt"
        text_file.unlink(missing_ok=True)
        expected_rules = """DL3002
DL3061
DL3066"""
        check_differences(expected_result1, expected_result2, output_folder_name = Path.cwd() / "test_outputs", unique_file = "results_test.txt")
        with open(Path.cwd() / "test_outputs/results_test.txt", "r") as f:
            actual_results = f.read()
        self.assertEqual(actual_results, expected_rules)

    def test_execute_hadolint(self):
        test_output_f = Path.cwd() / "test_outputs"
        test_output_f.mkdir(parents=True, exist_ok=True)
        
        with open(test_output_f / "results_df_test.txt", "w") as file:
            file.write("DL3009\nDL3020\nDL3059")

        result = execute_hadolint(-1, "executor/dockerfiles_test.zip", result_read = Path.cwd() / "test_outputs/results_df_test.txt")
        assert_frame_equal(data, result)
        
    def test_create_csv(self):
        csv_file = Path.cwd() / "test_outputs/results_test.csv"
        csv_file.unlink(missing_ok=True)
        create_csv(data, "results_test", output_folder=Path.cwd() / "test_outputs")
        expected_result = """FilePath,DefaultSeverity,RULEID,COUNT
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3009,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3059,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3059,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3059,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,error,DL3020,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,error,DL3020,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,error,DL3020,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,error,DL3020,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3059,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3059,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3059,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3059,1
dokcerfiles/00a1ad8e18e545851bb28ef23e49f69e6e9f75b9.Dockerfile,info,DL3059,1
"""

        with open("test_outputs/results_test.csv", "r") as f:
            actual_result = f.read()

        self.assertEqual(actual_result, expected_result)

def executor_test():
    suite = TestLoader().loadTestsFromTestCase(ExecutorTestCases)
    TextTestRunner(verbosity=2).run(suite)