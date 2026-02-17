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

    jupyter notebook --generate-config
    ```

## 4. How It Works (The Architecture)

This project follows a standard Data Science workflow:

### **1. The Data (`data/`)**
- **Raw Data**: You start with `train.csv` (used to teach the model) and `test.csv` (data the model has never seen).
- **Cleaned Data**: The notebook saves `cleaned_data.csv/json`. This is the data *after* we fill in missing values and convert text to numbers.
- **Predictions**: The final output is `predictions.csv`, which is your answer key for the test set.

### **2. The Logic (`src/preprocess.py`)**
- Instead of writing complex cleaning code inside the notebook (which can get messy), we put it in a separate Python file.
- The function `clean_titanic_data(df)`:
  - Fills missing ages with the median age.
  - Fills missing ports with the most common one.
  - Converts 'male'/'female' to 0/1.
  - Drops irrelevant columns like Name and Ticket.

### **3. The Analysis (`notebooks/titanic_analysis.ipynb`)**
- This is your "laboratory". It imports the cleaning logic, runs the training, and evaluates the results.
- **Model**: We use a **Random Forest Classifier**. Think of it as a committee of decision trees that vote on whether a passenger survived.
- **Training**: The model looks at patterns in `train.csv` (e.g., "Females in 1st class usually survived").
- **Prediction**: It applies those patterns to `test.csv` to generate the final predictions.

## Project Structure

- `notebooks/`: Contains the Jupyter notebook for analysis.
- `src/`: Contains source code for data preprocessing (`clean_titanic_data`).
- `data/`: Directory for storing dataset files.

## Disclaimer
- Point is to learn data cleaning and analysis.
- Not to build a production-ready model.
- This is AI-assisted project.