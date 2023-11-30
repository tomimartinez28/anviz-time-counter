import pandas as pd
from functions import rename_columns
# pandas settings
pd.set_option('display.max_rows', None)

# file to read
excel_file_path = '/Users/tomasmartinez/Downloads/anviz.xlsx'
df = pd.read_excel(excel_file_path)

# renaming columns
rename_columns(df)

# columns to split
column_to_split = '2'  # Assuming '2' is the name of the column, not a list
# Split the values in the specified column
df_split = df[column_to_split].apply(lambda x: pd.Series(str(x).split('-')))



# Concatenate the new columns to the original DataFrame
df = pd.concat([df, df_split], axis=1)


# Drop the original column with values separated by "-"
df = df.drop(column_to_split, axis=1)


# Drop columns 3 to 9
df = df.drop(df.columns[2:9], axis=1)
# Rename all columns with numbers
df_split.columns = [str(i + 1) for i in range(df_split.shape[1])]


print(df.iloc[:50, 5:15])

df.to_excel('/Users/tomasmartinez/Desktop/test.xlsx')