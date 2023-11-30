def start_date(periodo):
    start_date = data_entry.iloc[1,5].split(' ~ ')[0]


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