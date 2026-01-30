import pandas as pd
import os
import json

def test_brick():
    print("Running validation...")
    
    # Check parquet
    parquet_path = "brick/drugbank_open.parquet"
    if not os.path.exists(parquet_path):
        print(f"Error: {parquet_path} does not exist")
        exit(1)
        
    df = pd.read_parquet(parquet_path)
    print(f"Loaded {len(df)} records")
    
    if len(df) == 0:
        print("Error: DataFrame is empty")
        exit(1)
        
    required_cols = ['drugbank_id', 'common_name']
    for col in required_cols:
        if col not in df.columns:
            print(f"Error: Missing column {col}")
            exit(1)
            
    # Check metadata
    for f in ['brick.jsonld', 'provenance.jsonld', 'datapackage.json']:
        if not os.path.exists(f".bb/{f}"):
            print(f"Error: Missing metadata {f}")
            exit(1)
            
    print("Validation passed!")

if __name__ == "__main__":
    test_brick()
