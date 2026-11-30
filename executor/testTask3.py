#test executor.py
import sys

import executor.executor
import unittest
from comparator.comparator import *  
import pandas as pd

class TestComparator(unittest.TestCase):
#test compare_txt_files()
    def test_1(self):
    #write two basic files
        with open("file1.txt", "w") as f:
            f.write("content1\n")
        with open("file2.txt", "w") as f:
            f.write("content2\n")
        file1_path = "file1.txt"
        file2_path = "file2.txt"
        expected_result1 = ["content1\n"]
        expected_result2 = ["content2\n"]
        result = executor.compare_txt_files(file1_path, file2_path)
        self.assertEqual(result, (expected_result1, expected_result2))

    #test check_differences()
    def test_2(self):
       
        file1 = "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES\n"
        file2 = "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS\n"
        with open("expected_result.txt", "w") as f:
            expected_result = "NO DIFFERENCES FOUND\n"
            f.write(expected_result)
        
        result = executor.check_differences(file1, file2)
        with open(result, "r") as f:
            actual_result = f.read()
        self.assertEqual(actual_result, expected_result)
    #test execute_hadolint()
    def test_3(self):
        data = {
                    "FilePath": ["dokcerfiles/41918a32a84186bc09437e2f61579e25ebc080e0.Dockerfile", "dokcerfiles/014d957ecc7c22c4867a793a547ed4e9856a99c7.Dockerfile", "dokcerfiles/d20dcb08a9dac95a75097405b22b05f5e70aa4d2.Dockerfile"],
                    "DefaultSeverity": ["warning", "warning", "warning"],
                    "RULEID": ["DL3006", "DL3006", "DL3006"],
                    "COUNT": [1, 1, 1]
        
                }
        
        with open("input.txt", "w") as f:
                    expected_result = "DL3006\nDL3002\n"
                    f.write(expected_result)
        result = executor.execute_hadolint("input.txt")
        expected_df = pd.DataFrame(data)
        pd.testing.assert_frame_equal(result, expected_df)
        

    #test create_csv()
    def test_4(self):  
        
        data = {
            "FilePath": ["dokcerfiles/41918a32a84186bc09437e2f61579e25ebc080e0.Dockerfile", "dokcerfiles/014d957ecc7c22c4867a793a547ed4e9856a99c7.Dockerfile", "dokcerfiles/d20dcb08a9dac95a75097405b22b05f5e70aa4d2.Dockerfile"],
            "DefaultSeverity": ["warning", "warning", "warning"],
            "RULEID": ["DL3006", "DL3006", "DL3006"],
            "COUNT": ["1", "1", "1"]

        }
        df = pd.DataFrame(data)
        result = executor.create_csv(df)
        expected_result = "output.csv"
        #write csv file for comparison
        df.to_csv(expected_result, index=False)
        #read both result and expected_result for comparison
        with open(result, "r") as f:
            actual_result = f.read()
        with open(expected_result, "r") as f:
            expected_content = f.read()
        self.assertEqual(actual_result, expected_content)
def testTask3():
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(sys.modules[__name__])

    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)
#driver code if being run independently
if __name__ == "__main__":
   unittest.main()