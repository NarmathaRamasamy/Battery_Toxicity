DataSet Automation Script for Battery Toxicity 

This script categorises and assigns score to each category based on the hazardous effect on the chemicals on humans.

This version of the script requires users to manually map the hazard code and the score in a dictionary

hazard_code_table = {
    'D0': 0,
    'D1': {'5': 5, '3': 3, '1': 1},
    'D2': {'5': 5, '3': 3, '1': 1},
    'D3': {'5': 5, '3': 3, '1': 1},
    'D4': {'5': 5, '3': 3, '1': 1},
    'D5': {'5': 5, '3': 3, '1': 1},
    'D6': {'5': 5, '3': 3, '1': 1}
}

hazard_code_map = {
    'H200': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H302': {'cat': 'D6', 'score': hazard_code_table['D6']['1']},....
    }

Instructions to run the script

Check the version of the python in your system :

1. Open command prompt in windows
2. Run the command python3 --version
3. It should display a valid python version without any error

Install the required libraries by running this command in the terminal
    pip install -r requirements.txt

The name of the input file is Database.xlsx. Make sure the excel file and script are the same location.

Run the python script using the following command

./dataset_automation_v1.py

The resulting file will be saved as result_table.csv in the same location.


