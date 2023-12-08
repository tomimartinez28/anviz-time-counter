import pandas as pd


def rename_columns(df):
    df.rename(columns = {
        'Reporte diario de registros' : '0',
        'Unnamed: 1' : '1',
        'Unnamed: 2' : '2',
        'Unnamed: 3' : '3',
        'Unnamed: 4' : '4',
        'Unnamed: 5' : '5',
        'Unnamed: 6' : '6',
        'Unnamed: 7' : '7',
        'Unnamed: 8' : '8',
        'Unnamed: 9' : '9',

    }, inplace=True)


def string_to_time(df):
    # Specify the columns to convert (from column 3 to the last column)
    columns_to_convert = df.columns[2:]

    # Convert string representations to datetime objects for the specified columns
    for column in columns_to_convert:
        df[column] = pd.to_datetime(df[column], format='%H:%M:%S', errors='coerce')