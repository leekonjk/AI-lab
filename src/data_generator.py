import pandas as pd
import numpy as np
import os

class DataGenerator:
    def __init__(self, original_data_path):
        self.original_data_path = original_data_path
        self.df = None
        
    def load_original_data(self):
        # Load both datasets if available
        mat_path = self.original_data_path
        por_path = self.original_data_path.replace('student-mat.csv', 'student-por.csv')
        
        df_mat = pd.read_csv(mat_path, sep=';')
        
        if os.path.exists(por_path):
            df_por = pd.read_csv(por_path, sep=';')
            self.df = pd.concat([df_mat, df_por], ignore_index=True)
            print(f"Loaded combined original data: {len(self.df)} records")
        else:
            self.df = df_mat
            print(f"Loaded math original data: {len(self.df)} records")
            
    def generate_synthetic_data(self, n_samples=10000):
        print(f"\n=== Generating {n_samples} Synthetic Student Records ===")
        
        if self.df is None:
            self.load_original_data()
            
        synthetic_data = {}
        
        # For each column, generate data based on original distribution
        for column in self.df.columns:
            if self.df[column].dtype == 'object':
                # Categorical: Sample based on value counts probabilities
                probs = self.df[column].value_counts(normalize=True)
                synthetic_data[column] = np.random.choice(
                    probs.index, 
                    size=n_samples, 
                    p=probs.values
                )
            else:
                # Numerical: Sample from normal distribution with noise
                mean = self.df[column].mean()
                std = self.df[column].std()
                
                # Generate values
                values = np.random.normal(mean, std, n_samples)
                
                # Round to nearest integer if original was integer
                if np.issubdtype(self.df[column].dtype, np.integer):
                    values = np.round(values)
                    
                # Clip to min/max of original data to keep it realistic
                min_val = self.df[column].min()
                max_val = self.df[column].max()
                values = np.clip(values, min_val, max_val)
                
                synthetic_data[column] = values

        # Create DataFrame
        syn_df = pd.DataFrame(synthetic_data)
        
        # Enforce logical constraints (Logic Rules)
        # Rule 1: G3 (Final) usually correlates with G1 and G2
        # We add some noise to make it realistic but keep the trend
        syn_df['G2'] = syn_df['G1'] + np.random.normal(0, 2, n_samples)
        syn_df['G3'] = syn_df['G2'] + np.random.normal(0, 2, n_samples)
        
        # Clip grades to 0-20
        for col in ['G1', 'G2', 'G3']:
            syn_df[col] = np.clip(syn_df[col], 0, 20).astype(int)
            
        # Rule 2: High absences might lower grades slightly
        syn_df['absences'] = np.clip(syn_df['absences'], 0, 93).astype(int)
        
        print("Data generation complete!")
        return syn_df

    def save_data(self, df, output_path):
        df.to_csv(output_path, sep=';', index=False)
        print(f"Saved synthetic dataset to: {output_path}")

if __name__ == "__main__":
    generator = DataGenerator('data/student-mat.csv')
    df_syn = generator.generate_synthetic_data(n_samples=10000)
    generator.save_data(df_syn, 'data/student-big.csv')
