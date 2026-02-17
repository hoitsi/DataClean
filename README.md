# Titanic ML Project

This project predicts survival on the Titanic using a Random Forest Classifier.

## Setup

1.  **Install Requirements**
    Make sure you have Python installed. Install the dependencies using:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Usage**
    The project is set up to use the `data/train.csv` file you provided.
    
    To run the analysis:
    ```bash
    jupyter notebook notebooks/titanic_analysis.ipynb
    ```

2.  **Workflow**
    The notebook follows these steps:
    - Loads `data/train.csv`.
    - Performs basic Exploratory Data Analysis (EDA).
    - Cleans the data using the `src/preprocess.py` module.
    - Saves cleaned training data to `data/cleaned_data.csv` and `data/cleaned_data.json`.
    - Splits the data into training and testing sets.
    - Trains a Random Forest Classifier.
    - Evaluates the model with accuracy and classification report.

3.  **Browser Configuration**
    If Jupyter opens in the wrong browser (e.g., Firefox instead of Chrome), you can specify your browser explicitly:
    ```bash
    # Example for Chrome
    jupyter notebook --browser=google-chrome notebooks/titanic_analysis.ipynb
    
    # Or set the BROWSER environment variable
    export BROWSER=google-chrome
    jupyter notebook notebooks/titanic_analysis.ipynb
    ```
    Alternatively, generate a config file to verify settings:
    ```bash
    jupyter notebook --generate-config
    ```

## Project Structure

- `notebooks/`: Contains the Jupyter notebook for analysis.
- `src/`: Contains source code for data preprocessing (`clean_titanic_data`).
- `data/`: Directory for storing dataset files.

## Disclaimer
- Point is to learn data cleaning and analysis.
- Not to build a production-ready model.
- This is AI-assisted project.