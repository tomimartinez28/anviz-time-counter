import pandas as pd
import string
import numpy as np


# Assuming df is your DataFrame
excel_file_path = '/Users/tomasmartinez/Downloads/anviz.xls'


def count_time(excel_file_path):
    df = pd.read_excel(excel_file_path)

    
    # Split the values in the specified column
    column_to_split = 'Unnamed: 2'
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
    

    
    # INSERTAR UNA FILA ANTES DEL NOMBRE
    nuevas_filas = []
    for _, fila in df.iterrows():
        
        valor = fila.iloc[0]
        print('Valor: ', valor)
        if pd.notna(valor) and isinstance(valor, (int, np.integer)):
            nuevas_filas.append([np.nan] * len(df.columns))
        
        nuevas_filas.append(fila.tolist())
   
   # Reconstruir DataFrame
    df = pd.DataFrame(nuevas_filas, columns=df.columns)
    df = df.reset_index(drop=True)
    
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


    


    # Guardar el DataFrame estilizado en un nuevo archivo Excel
    return df.to_excel('/Users/tomasmartinez/downloads/counted.xlsx', engine='openpyxl', index=True)

count_time(excel_file_path)