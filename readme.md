# Archer Field Creation Bot

## About the Project

This is a Python application that uses Selenium to automate the creation of new fields in the Archer IRM application. It reads field details (Field Name, Description, and Type) from a CSV file and creates them in Archer.

## Getting Started

Follow these steps to get the application up and running.

### Prerequisites

*   Python 3.6 or higher
*   Google Chrome browser

### Installation

1.  Clone the repository:
    ```sh
    git clone <repository_url>
    ```
2.  Install the required packages:
    ```sh
    pip install -r requirements.txt
    ```

## Configuration

Before running the application, you need to configure it with your Archer IRM instance details.

1.  **Enter your credentials:**
    Open the `src/config.py` file and replace the placeholder values for `ARCHER_URL`, `ARCHER_USERNAME`, and `ARCHER_PASSWORD` with your actual credentials.

2.  **Update the element IDs:**
    Open the `src/archer_service.py` file and update the following placeholder element IDs with the actual IDs from your Archer IRM instance. You can use your browser's developer tools to find these IDs.

    *   In the `login` method:
        *   `username_field_id`
        *   `password_field_id`
        *   `login_button_id`
    *   In the `create_field` method:
        *   `field_name_input_id`
        *   `description_input_id`
        *   `field_type_dropdown_id`
        *   `save_button_id`

3.  **Update the navigation logic:**
    In the `create_field` method in `src/archer_service.py`, you will need to add the navigation logic to get to the field creation page. The file contains a commented-out example of how this might be done.

## Usage

1.  **Prepare your data:**
    Open the `data/data.csv` file and replace the sample data with your own. The file must have the following columns: `Field Name`, `Description`, and `Type`.

2.  **Run the application:**
    ```sh
    python3 src/main.py
    ```

3.  **Check the logs:**
    The application will create a log file named `app.log` in the root directory. This file contains detailed information about the script's execution.

## CSV File Format

The `data/data.csv` file must have the following columns:

*   `Field Name`: The name of the field to be created.
*   `Description`: The description of the field.
*   `Type`: The type of the field. The values in this column must match the options available in the "Type" dropdown in your Archer instance.
