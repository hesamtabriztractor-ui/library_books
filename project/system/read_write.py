import pandas as pd

import os


class ToExcel:
    @staticmethod
    def read_from_excel():
        if not os.path.exists("data/book.xlsx"):
            return pd.DataFrame(columns=['title', 'page', 'author', 'borrow_time', 'retrieving_time'])
        data = pd.read_excel('data/book.xlsx', engine='openpyxl')
        return data

    @staticmethod
    def write_to_excel(new_data):
        os.makedirs('data', exist_ok=True)
        if os.path.exists('data/book.xlsx'):
            old_data = pd.read_excel('data/book.xlsx', engine='openpyxl')
        else:
            old_data = pd.DataFrame(columns=['title', 'page', 'author', 'borrow_time', 'retrieving_time'])
        data = pd.concat([old_data, pd.DataFrame([new_data])], ignore_index=True)
        data.to_excel('data/book.xlsx', index=False, engine='openpyxl')

    @staticmethod
    def edit_data(index,new_data, dt):
        data = ToExcel.read_from_excel()
        data[dt]=data[dt].astype('object')
        data.at[index,dt]=new_data
        data.to_excel("data/book.xlsx", index=False)


    @staticmethod
    def remove_data(index):
        data = ToExcel.read_from_excel()
        data = data.drop(index)
        data.to_excel('data/book.xlsx', index=False)
