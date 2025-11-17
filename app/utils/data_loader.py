import pandas as pd

def loadData(file_path):
    try:
        data = pd.read_csv(file_path)
        data = data.rename(columns={
    'Retail Selling Price (Rsp) Of Petrol And Diesel (UOM:INR/L(IndianRupeesperLitre)), Scaling Factor:1': 'PD RSP'
})

        return data
    except Exception as e:
        print(f"Error loading data from {file_path}: {e}")
        return None