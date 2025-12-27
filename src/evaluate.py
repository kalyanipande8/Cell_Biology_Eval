import pandas as pd
import numpy as np
import os

def load_data(filepath):
    """Loads the evaluation data from a CSV file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return pd.read_csv(filepath)

def analyze_performance(df):
    """Analyzes the model performance based on scores."""
    print("--- Evaluation Report ---")
    print(f"Total Questions Evaluated: {len(df)}")
    
    if 'score' in df.columns:
        avg_score = df['score'].mean()
        print(f"Average Score: {avg_score:.2f} / 5.0")
        
        print("\nScore Distribution:")
        print(df['score'].value_counts().sort_index())
    else:
        print("No 'score' column found in dataset.")

    if 'category' in df.columns and 'score' in df.columns:
        print("\nAverage Score by Category:")
        print(df.groupby('category')['score'].mean())

def main():
    data_path = os.path.join(os.path.dirname(__file__), '../data/questions_sample.csv')
    
    try:
        df = load_data(data_path)
        analyze_performance(df)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
