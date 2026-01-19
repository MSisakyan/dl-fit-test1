import pandas as pd
def row_col_num(filename):
    with open(filename, 'r') as f:
        size = pd.read_csv(f)
        shape = size.shape
        return f'В таблице {shape[0]} строк и {shape[1]} столбцов'