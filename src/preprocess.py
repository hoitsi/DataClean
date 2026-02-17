import pandas as pd
import numpy as np

def clean_titanic_data(df):
    """
    Cleans the Titanic dataset.
    
    Args:
        df (pd.DataFrame): The raw Titanic DataFrame.
        
    Returns:
        pd.DataFrame: The cleaned DataFrame.
    """
    # Create a copy to avoid SettingWithCopyWarning
    df = df.copy()
    
    # Fill 'age' missing values with median
    if 'age' in df.columns:
        df['age'] = df['age'].fillna(df['age'].median())
    elif 'Age' in df.columns:
         df['Age'] = df['Age'].fillna(df['Age'].median())
        
    # Fill 'embarked' missing values with mode
    if 'embarked' in df.columns:
        mode_embarked = df['embarked'].mode()[0]
        df['embarked'] = df['embarked'].fillna(mode_embarked)
    elif 'Embarked' in df.columns:
        mode_embarked = df['Embarked'].mode()[0]
        df['Embarked'] = df['Embarked'].fillna(mode_embarked)
        
    # Map 'sex' to 0 and 1
    # Check for lowercase 'sex' or capitalized 'Sex'
    sex_col = 'sex' if 'sex' in df.columns else 'Sex'
    if sex_col in df.columns:
        # Assuming male/female string values. 
        # If already numeric, this map might turn them to NaN if not handled, 
        # but sns dataset is strings 'male'/'female'.
        df[sex_col] = df[sex_col].map({'male': 0, 'female': 1})
        
    # Drop 'deck', 'cabin', 'ticket', 'name'
    # Handle both lower and capitalized versions just in case
    cols_to_drop = [
        'deck', 'cabin', 'ticket', 'name',
        'Deck', 'Cabin', 'Ticket', 'Name'
    ]
    df = df.drop(columns=[c for c in cols_to_drop if c in df.columns], errors='ignore')
    
    return df
