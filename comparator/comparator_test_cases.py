import sys
import unittest
from comparator.comparator import *  
import yaml
#test input data for comparator functions
data = [
    {
        "element1":{
            "name":"other",
              "requirements":[
                    "reqx"
                    "req",
                    "req3"
              ]
                
        },

        "element2":{
            "name":"other1",
              "requirements":[
                 "reqa",
                 "reqb",
                 "req3"
              ]
        },

            "element3":{
                "name":"other",
                  "requirements":[
                     "example",
                     "req2",
                     "reqm"
                  ]
        }
           
 
   
    },
   
]
data1 =[

    {
        "element1":{
            "name":"thing",
              "requirements":[
                 "req1",
                 "req2",
                 "req3"
              ]
        },

        "element2":{
                    "name":"thing1",
                      "requirements":[
                         "reqa",
                         "reqb",
                         "req3"
                      ]
                },
                "element3":{
                    "name":"thing",
                      "requirements":[
                         "example",
                         "req2",
                         "req3"
                      ]
                }
 
    }

]

data_dict = {
        "element1":{
            "name":"other",
              "requirements":[
                 "reqx",
                 "req",
                 "req3"
              ]
                
        },

        "element2":{
            "name":"other1",
              "requirements":[
                 "reqa",
                 "reqb",
                 "req3"
              ]
        },

            "element3":{
                "name":"other",
                  "requirements":[
                     "example",
                     "req2",
                     "reqm"
                  ]
        }
           
 
   
    }

data1_dict = { 
        "element1":{
            "name":"thing",
              "requirements":[
                 "req1",
                 "req2",
                 "req3"
              ]
        },

        "element2":{
                    "name":"thing1",
                      "requirements":[
                         "reqa",
                         "reqb",
                         "req3"
                      ]
                },
                "element3":{
                    "name":"thing",
                      "requirements":[
                         "example",
                         "req2",
                         "req3"
                      ]
                }
 
    }
#create YAML files for test function1
def create_yaml():

    with open("test_input.yaml", "w") as file:
        yaml.dump(data, file, sort_keys=False)


    with open("test_input1.yaml", "w") as file:
        yaml.dump(data1, file, sort_keys=False)

    return "test_input.yaml", "test_input1.yaml"


class ComparatorTestCases(unittest.TestCase):
    def test_function1(self):
        #create files

            file1, file2 = create_yaml()
            expected1 = data
            expected2 = data1
            
            self.assertEqual(collect_yaml_files(file1, file2), (expected1, expected2))
        

    def test_function2(self):
        #example test for compare_yaml_files_by_names function


            file1, file2 = data_dict, data1_dict
            output_file = compare_yaml_files_by_names(file1, file2)
            #file is the output file containing the differences in element names
            #expected_output is just text representing the expected content of the output file
            expected_output = """Only in data1:
other
other1
Only in data2:
thing
thing1
"""
            with open(output_file, "r") as file:
                actual = file.read()
            print(actual)
            print(expected_output)
            self.assertEqual(actual, expected_output)
           

    def test_function3(self):
        expected_output = """Only in data1:
req
reqm
reqx
Only in data2:
req1
"""
        #above is expected output for the comparison of requirements
        
        file1, file2 = data_dict, data1_dict
        #file data

        output_file = compare_yaml_files_by_requirements(file1, file2)
        with open(output_file, "r") as file:
            actual = file.read()
        print(actual)
        print(expected_output)
        self.assertEqual(actual, expected_output)

def testTask2():
    create_yaml()
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(sys.modules[__name__])

    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)

if __name__ == '__main__':
    create_yaml()
    unittest.main()