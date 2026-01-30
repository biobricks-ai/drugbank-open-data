import pandas as pd
import os
import glob
import pyarrow as pa
import pyarrow.parquet as pq

def build_brick():
    csv_files = glob.glob("download/*.csv")
    if not csv_files:
        files = glob.glob("download/**/*", recursive=True)
        csv_files = [f for f in files if f.endswith(".csv")]
        
    if not csv_files:
        raise FileNotFoundError("No CSV file found in download/")
    
    csv_path = csv_files[0]
    print(f"Processing {csv_path}...")
    
    # Try reading with different delimiters if needed, but vocabulary is usually comma
    try:
        df = pd.read_csv(csv_path)
    except:
        df = pd.read_csv(csv_path, sep='\t')
        
    df.columns = [c.lower().replace(" ", "_").replace("-", "_") for c in df.columns]
    
    print("Columns found:", df.columns.tolist())
    
    output_path = "brick/drugbank_open.parquet"
    
    for col in df.select_dtypes(['object']).columns:
        df[col] = df[col].astype(str)
        
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    
    print(f"Saved brick to {output_path} with {len(df)} records")

if __name__ == "__main__":
    build_brick()
