## Importing the libraries

import pandas as pd
import regex as re
import csv

## Loading the input file
input_file_name = "Database.xlsx"

df = pd.read_excel(input_file_name)

## Get the unique hazard code values in the dataset provided above
hazard_class_data = df["Hazard class, category and statement code(s)"]
hazard_classes = set()
for hazard_item in hazard_class_data:
    pattern = r"\bH\d{3}\b"
    hazard_code_list = re.findall(pattern, hazard_item)
    for code in hazard_code_list:
        hazard_classes.add(code)
print(hazard_classes)


## Map the hazard code from above with the score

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
    # Physical Hazards
    'H200': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H201': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H203': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H220': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H221': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H224': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H225': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H226': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H228': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H240': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H241': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H242': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H250': {'cat': 'D0', 'score': hazard_code_table['D0']}, 
    'H251': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H252': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H260': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H261': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H270': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H271': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H272': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H290': {'cat': 'D0', 'score': hazard_code_table['D0']},

    # D6: Acute Toxicity (Health & Environmental)
    'H300': {'cat': 'D6', 'score': hazard_code_table['D6']['5']}, # Fatal if swallowed
    'H310': {'cat': 'D6', 'score': hazard_code_table['D6']['5']}, # Fatal in contact with skin
    'H330': {'cat': 'D6', 'score': hazard_code_table['D6']['5']}, # Fatal if inhaled
    'H400': {'cat': 'D6', 'score': hazard_code_table['D6']['5']}, # Very toxic to aquatic life
    
    'H301': {'cat': 'D6', 'score': hazard_code_table['D6']['3']}, # Toxic if swallowed
    'H311': {'cat': 'D6', 'score': hazard_code_table['D6']['3']}, # Toxic in contact with skin
    'H331': {'cat': 'D6', 'score': hazard_code_table['D6']['3']}, # Toxic if inhaled
    
    'H302': {'cat': 'D6', 'score': hazard_code_table['D6']['1']}, # Harmful if swallowed
    'H312': {'cat': 'D6', 'score': hazard_code_table['D6']['1']}, # Harmful in contact with skin
    'H332': {'cat': 'D6', 'score': hazard_code_table['D6']['1']}, # Harmful if inhaled

    'H304': {'cat': 'D0', 'score': hazard_code_table['D0']},      # Aspiration Toxicity (Not mapped)

    # D5: Irritation and Corrosivity
    'H314': {'cat': 'D5', 'score': hazard_code_table['D5']['5']}, # Skin Corr 1 - Severe Irreversible
    'H318': {'cat': 'D5', 'score': hazard_code_table['D5']['5']}, # Eye Dam 1 - Severe Irreversible
    'H315': {'cat': 'D5', 'score': hazard_code_table['D5']['3']}, # Skin Irrit 2 - Reversible
    'H319': {'cat': 'D5', 'score': hazard_code_table['D5']['3']}, # Eye Irrit 2 - Reversible
    'H317': {'cat': 'D5', 'score': hazard_code_table['D5']['3']}, # Skin Sensitization (Assigned moderate)

    # Specific Target Organ Toxicity (STOT) / Respiratory
    'H334': {'cat': 'D0', 'score': hazard_code_table['D0']}, 
    'H335': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H336': {'cat': 'D0', 'score': hazard_code_table['D0']},
    'H370': {'cat': 'D0', 'score': hazard_code_table['D0']}, 
    'H371': {'cat': 'D0', 'score': hazard_code_table['D0']}, 
    'H372': {'cat': 'D0', 'score': hazard_code_table['D0']}, 
    'H373': {'cat': 'D0', 'score': hazard_code_table['D0']}, 

    # D2: Mutagenicity
    'H340': {'cat': 'D2', 'score': hazard_code_table['D2']['5']}, # Class 1
    'H341': {'cat': 'D2', 'score': hazard_code_table['D2']['3']}, # Class 2

    # D1: Carcinogenicity
    'H350': {'cat': 'D1', 'score': hazard_code_table['D1']['5']}, # Cat 1
    'H351': {'cat': 'D1', 'score': hazard_code_table['D1']['3']}, # Cat 2

    # D3: Reproductive Toxicity
    'H360': {'cat': 'D3', 'score': hazard_code_table['D3']['5']}, # Clear Evidence
    'H361': {'cat': 'D3', 'score': hazard_code_table['D3']['3']}, # Suspected
    'H362': {'cat': 'D3', 'score': hazard_code_table['D3']['1']}, # Lactation (Assigned minor/1)

    # Aquatic Chronic (Mapped sequentially to D6 based on severity)
    'H410': {'cat': 'D6', 'score': hazard_code_table['D6']['5']}, # Chronic 1
    'H411': {'cat': 'D6', 'score': hazard_code_table['D6']['3']}, # Chronic 2
    'H412': {'cat': 'D6', 'score': hazard_code_table['D6']['1']}, # Chronic 3
    'H413': {'cat': 'D6', 'score': hazard_code_table['D6']['1']}, # Chronic 4
    
    # Ozone
    'H420': {'cat': 'D0', 'score': hazard_code_table['D0']}       # Not applicable to D1-D6
}


def calculate_scores(hazard_string):
    scores = {'D1': 0, 'D2': 0, 'D3': 0, 'D4': 0, 'D5': 0, 'D6': 0}
    if not isinstance(hazard_string, str):
        return pd.Series(scores)
        
    codes = h_code_pattern.findall(hazard_string)
    for code in codes:
        if code in hazard_code_map:
            cat = hazard_code_map[code]['cat']
            score = hazard_code_map[code]['score']
            if cat != 'D0':
                scores[cat] = max(scores[cat],score)
                
    return pd.Series(scores)

# Generate the scores into an entirely NEW DataFrame
# This does not touch raw_df at all.
scores_df = raw_df['Hazard class, category and statement code(s)'].apply(calculate_scores)

# Create the final output DataFrame by concatenating the columns we want
# We take Name & CAS from raw_df, and stitch them horizontally (axis=1) to scores_df
result_df = pd.concat([raw_df[['Substance name', 'CAS number']], scores_df], axis=1)

# Rename the columns on our new DataFrame
result_df.rename(columns={'Substance name': 'name', 'CAS number': 'CAS'}, inplace=True)

# Export the new DataFrame
result_df.to_csv('result_table.csv', index=False)