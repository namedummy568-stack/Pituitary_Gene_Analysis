
import pandas as pd
import numpy as np

def load_gene_expression_data(filepath):
    """
    Loads gene expression data from a CSV file.
    """
    try:
        df = pd.read_csv(filepath)
        print(f"Successfully loaded data from {filepath}")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None
    except Exception as e:
        print(f"An error occurred while loading data: {e}")
        return None

def normalize_data(df):
    """
    Applies a simple min-max normalization to the gene expression data.
    """
    if df is None or df.empty:
        return df
    
    df_normalized = df.copy()
    for column in df.columns:
        if pd.api.types.is_numeric_dtype(df[column]):
            min_val = df[column].min()
            max_val = df[column].max()
            if max_val - min_val > 0:
                df_normalized[column] = (df[column] - min_val) / (max_val - min_val)
            else:
                df_normalized[column] = 0 # All values are the same
    print("Data normalized.")
    return df_normalized

def process_pomc_gene(data):
    """
    Simulates processing of POMC gene data.
    This function would typically involve specific bioinformatics steps
    like quality control, alignment, quantification, and differential
    expression analysis for the POMC gene.
    For this synthetic example, we'll simulate some basic processing steps.
    
    Args:
        data (pd.DataFrame): A DataFrame containing gene expression data,
                             expected to have a 'POMC_Expression' column.
                             
    Returns:
        pd.DataFrame: A DataFrame with processed POMC gene data,
                      including a simulated 'POMC_Activity_Score'.
    """
    if data is None or data.empty:
        print("No data provided for POMC gene processing.")
        return pd.DataFrame()

    if 'POMC_Expression' not in data.columns:
        print("Warning: 'POMC_Expression' column not found. Simulating it.")
        # Simulate POMC expression if not present
        data['POMC_Expression'] = np.random.rand(len(data)) * 100 + 50 # Random expression levels

    print("Starting POMC gene data processing...")
    
    # Step 1: Basic filtering (e.g., remove low expression values)
    filtered_data = data[data['POMC_Expression'] > 10].copy()
    print(f"Filtered data: {len(data) - len(filtered_data)} rows removed due to low POMC expression.")
    
    # Step 2: Simulate a complex calculation for POMC activity
    # This could represent transcription factor binding, protein interaction, etc.
    filtered_data['POMC_Activity_Score'] = np.log1p(filtered_data['POMC_Expression']) * np.random.uniform(0.8, 1.2, len(filtered_data))
    print("Calculated POMC Activity Score.")
    
    # Step 3: Add a hypothetical quality check flag
    filtered_data['Quality_Flag'] = np.where(filtered_data['POMC_Activity_Score'] > 3, 'High_Confidence', 'Low_Confidence')
    print("Applied quality flags.")
    
    print("POMC gene data processing complete.")
    return filtered_data

if __name__ == "__main__":
    # Example Usage
    print("--- Running example usage for data_processor.py ---")
    
    # Create synthetic data
    synthetic_data = pd.DataFrame({
        'Sample_ID': [f'Sample_{i+1}' for i in range(10)],
        'GeneA_Expression': np.random.rand(10) * 200,
        'POMC_Expression': [15, 5, 80, 120, 30, 7, 90, 40, 150, 25],
        'GeneC_Expression': np.random.rand(10) * 150
    })
    print("
Synthetic Raw Data:")
    print(synthetic_data)
    
    # Process POMC gene data
    processed_pomc_data = process_pomc_gene(synthetic_data.copy())
    print("
Processed POMC Gene Data:")
    print(processed_pomc_data)
    
    # Demonstrate normalization
    normalized_synthetic_data = normalize_data(synthetic_data.copy())
    print("
Normalized Synthetic Data:")
    print(normalized_synthetic_data)
    
    print("
--- Example usage finished ---")
