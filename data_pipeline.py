import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

class DataPipeline:
    def __init__(self):
        print("Data Pipeline Initialized")
    
    def extract_data(self):
        print("\nSTEP 1: Extracting data...")
        
        dates = pd.date_range(start='2026-01-01', end='2026-06-24', freq='D')
        
        data = {
            'date': dates,
            'user_id': np.random.randint(1, 500, len(dates)),
            'transaction_amount': np.random.uniform(10, 1000, len(dates)),
            'category': np.random.choice(['Electronics', 'Fashion', 'Food', 'Services'], len(dates))
        }
        
        df = pd.DataFrame(data)
        print(f"Extracted {len(df)} records")
        print(df.head())
        
        return df
    
    def transform_data(self, df):
        print("\nSTEP 2: Transforming data...")
        
        df['date'] = pd.to_datetime(df['date'])
        df['transaction_amount'] = pd.to_numeric(df['transaction_amount'], errors='coerce')
        
        df = df.dropna()
        df['transaction_amount'] = df['transaction_amount'].clip(lower=0, upper=10000)
        
        df['year'] = df['date'].dt.year
        df['month'] = df['date'].dt.month
        df['day'] = df['date'].dt.day
        
        print(f"Transformed {len(df)} records")
        
        return df
    
    def aggregate_data(self, df):
        print("\nSTEP 3: Aggregating data...")
        
        daily_summary = df.groupby('date').agg({
            'transaction_amount': ['sum', 'mean', 'count']
        }).round(2)
        
        category_summary = df.groupby('category').agg({
            'transaction_amount': ['sum', 'mean']
        }).round(2)
        
        print("Daily Summary:")
        print(daily_summary.head())
        
        print("\nCategory Summary:")
        print(category_summary)
        
        return daily_summary, category_summary
    
    def save_results(self, df, daily_summary, category_summary):
        print("\nSTEP 4: Saving results...")
        
        df.to_csv('data_processed.csv', index=False)
        daily_summary.to_csv('daily_summary.csv')
        category_summary.to_csv('category_summary.csv')
        
        print("Files saved successfully!")
        print("  - data_processed.csv")
        print("  - daily_summary.csv")
        print("  - category_summary.csv")
    
    def run(self):
        print("="*60)
        print("DOCKER DATA PIPELINE")
        print("="*60)
        
        df = self.extract_data()
        df = self.transform_data(df)
        daily_summary, category_summary = self.aggregate_data(df)
        self.save_results(df, daily_summary, category_summary)
        
        print("\n" + "="*60)
        print("PIPELINE COMPLETED SUCCESSFULLY!")
        print("="*60)

if __name__ == "__main__":
    pipeline = DataPipeline()
    pipeline.run()