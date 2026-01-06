import dagster as dg
import pandas as pd
import os

BASE_DIR = os.path.dirname(__file__)


sample_data_file = os.path.join(BASE_DIR,"data","sample_data.csv")
processed_data_file = os.path.join(BASE_DIR,"data","processed_data.csv")

@dg.asset
def processed_data():
    dataFile=  pd.read_csv(sample_data_file)
    
    dataFile["age_group"] = pd.cut(dataFile["age"], bins=[0,30,40,100], labels=["young", "middle", "old"])
    dataFile.to_csv(processed_data_file, index=False)
    
    return "Data loaded successfully"
    
    