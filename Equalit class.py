import pandas as pd
import numpy as np

def classify_equality_scores(input_filename, output_filename):
    # 1. Load the original Excel file
    df = pd.read_excel(input_filename)
    
    # 2. Define the conditions based on the Equality Score ranges
    conditions = [
        (df['Equality Score'] >= -10) & (df['Equality Score'] <= 10),
        ((df['Equality Score'] < -10) & (df['Equality Score'] >= -20)) | ((df['Equality Score'] > 10) & (df['Equality Score'] <= 20)),
        (df['Equality Score'] < -20) | (df['Equality Score'] > 20)
    ]
    
    # 3. Define the corresponding classes
    choices = ['Fair', 'Unfair', 'Highly Discriminative']
    
    # 4. Create the new column using numpy.select
    df['Equality class'] = np.select(conditions, choices, default='Unknown')
    
    # 5. Export the updated DataFrame to a new Excel file
    df.to_excel(output_filename, index=False)
    print(f"Success! Processed {len(df)} rows and saved to '{output_filename}'.")

# Run the function on your files
if __name__ == "__main__":
    # Replace these names if your files are named differently
    input_file = 'Task 5 Equality Table.xlsx'
    output_file = 'Task 5 Equality Table_Classified.xlsx'
    
    classify_equality_scores(input_file, output_file)