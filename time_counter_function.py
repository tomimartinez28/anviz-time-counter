import pandas as pd
import string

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



# Assuming df is your DataFrame
excel_file_path = '/Users/tomasmartinez/Downloads/anviz.xlsx'


def count_time(excel_file_path):
    df = pd.read_excel(excel_file_path)

    # Renaming columns
    rename_columns(df)
    

    # Replace blank spaces in column 3
    df['2'] = df['2'].replace(' ', '')
    
    
    # Split the values in the specified column
    column_to_split = '2'
    df_split = df[column_to_split].apply(lambda x: pd.Series(str(x).split('-')))
    
    # Concatenate the new columns to the original DataFrame
    df = pd.concat([df, df_split], axis=1)

    # Drop the original column with values separated by "-"
    df = df.drop(column_to_split, axis=1)

    # Drop columns 3 to 9
    df = df.drop(df.columns[2:9], axis=1)

    # Rename all columns with numbers
    df.columns = [str(i + 1) for i in range(df.shape[1])]
    

    # Replace blank spaces in column 3 and onward
    columns_to_clean = df.columns[2:]
    df[columns_to_clean] = df[columns_to_clean].map(lambda x: str(x).strip() if isinstance(x, str) else x)
    
    # Specify the columns to convert (from column 3 to the last column)
    columns_to_convert = df.columns[2:]

    # Convert string representations to datetime objects for the specified columns
    for column in columns_to_convert:
        df[column] = pd.to_datetime(df[column], format='%H:%M:%S', errors='coerce').apply(lambda x: x.time() if pd.notna(x) else pd.NaT)
   
    # Perform the operation on columns based on their values
    columns_to_operate = df.columns[2:]

    # Ensure that columns_to_operate has an even length
    if len(columns_to_operate) % 2 != 0:
        columns_to_operate = columns_to_operate[:-1]
        



    # Obtener las letras de las columnas en Excel
    def get_excel_column_letter(index):
        index = int(index)
        if index < 0:
            raise ValueError("El índice de la columna debe ser no negativo")
        letters = string.ascii_uppercase
        result = ""
        while index >= 0:
            result = letters[index % 26] + result
            index = (index // 26) - 1
        return result
    
   

    # =============================================================================================
    # Limpieza de datos a presentar ⬇ ⬇ ⬇ 
    # Identificar las filas que contienen "Generado por:ADMIN" en la columna con índice 1

    rows_to_remove = df[df['1'].str.contains('Generado por:ADMIN', na=False)].index



    # Eliminar la fila actual y las dos filas siguientes

    for index_to_remove in rows_to_remove:
        try:
            df = df.drop(index=index_to_remove)
            df = df.drop(index=index_to_remove-1)
            df = df.drop(index=index_to_remove+1)
            df = df.drop(index=index_to_remove+2)

        except KeyError as e:
            print('Llego al ultimo indice: ', e)

    # Restablecer los índices después de eliminar las filas
    df = df.reset_index(drop=True)


    # =============================================================================================


    def formula_creator(row):
        formula_args = []
        for i in range(0, len(columns_to_operate), 2):
            start_column = get_excel_column_letter(columns_to_operate[i])
            end_column = get_excel_column_letter(columns_to_operate[i + 1])
            calculo = f'({end_column}{row + 2}-{start_column}{row + 2})'
            formula_args.append(calculo)
            formula = '+'.join(formula_args)
            formula = '='+formula
        return formula


    df['TotalTimeFormula'] = df.apply(lambda row: formula_creator(row.name), axis=1)

    
    # Convertir fechas en formato "yyyy-mm-dd hh:mm:ss" a "dd-mm-yyyy" en la columna '1'
    df.to_excel('/Users/tomasmartinez/downloads/test1.xlsx', engine='openpyxl', index=True)
    """ print(type(df.iloc[4, 0])) """
    print(type(df['1']))
    if type(df['1']) == int:
        print('ES ENTEROOO!')
        df['1'] = ''
    else:
        
        df['1'] = pd.to_datetime(df['1'], errors='coerce').dt.strftime('%d/%m/%Y')

    df.to_excel('/Users/tomasmartinez/downloads/test1.xlsx', engine='openpyxl', index=True)





    # Identificar las filas donde la columna de fecha es un tipo de dato entero
    name_rows = df[pd.to_numeric(df['1'], errors='coerce').notna()].index
    
   

    # Guardar el DataFrame estilizado en un nuevo archivo Excel
    return df.to_excel('/Users/tomasmartinez/downloads/contadas_styled.xlsx', engine='openpyxl', index=True)

count_time(excel_file_path)