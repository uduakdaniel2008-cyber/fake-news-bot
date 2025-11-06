# Fake News Detector Streamlit App

This is a Streamlit application that acts as a fake news detector. It checks news headlines or articles against a directory of known claims to determine if they are similar to fake or true claims.

## Setup and Installation

1.  **Clone the repository (if applicable) or ensure all files are in one directory.**

2.  **Install the required Python packages.**
    It's recommended to use a virtual environment for this project.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Ensure `claims_directory.csv` is present.**
    Make sure the `claims_directory.csv` file is in the same directory as `streamlit_app.py`. This file contains the claims and their fake/true status, along with their sources.

## How to Run the Application

1.  **Open your terminal or command prompt.**

2.  **Navigate to the project directory.**
    ```bash
    cd "c:\Users\DANIEL\Documents\trae_projects\Fake News Directory BOT"
    ```

3.  **Run the Streamlit application:**
    ```bash
    streamlit run streamlit_app.py
    ```

4.  **Access the App.**
    Streamlit will open the application in your default web browser, usually at `http://localhost:8501`.

## How to Use the App

1.  **Enter News:** Type or paste a news headline or article into the text area.
2.  **Check News:** Click the "Check News" button.
3.  **View Results:** The app will display whether the input is similar to a known fake or true claim, along with information about the source's reliability.