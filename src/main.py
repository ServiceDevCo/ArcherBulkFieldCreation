import pandas as pd
import config
from archer_service import ArcherService
import logging

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler("app.log"),
                        logging.StreamHandler()
                    ])

def read_data(filepath):
    """
    Reads the data from the CSV file.
    """
    try:
        df = pd.read_csv(filepath)
        return df
    except FileNotFoundError:
        print(f"Error: The file at {filepath} was not found.")
        return None

def main():
    """
    Main function to run the script.
    """
    logging.info("Loading configuration...")
    logging.info(f"URL: {config.ARCHER_URL}")
    logging.info(f"Username: {config.ARCHER_USERNAME}")

    data = read_data("data/data.csv")
    if data is None:
        logging.error("Could not read data file. Exiting.")
        return

    logging.info("Initializing Archer service...")
    service = ArcherService(config.ARCHER_URL, config.ARCHER_USERNAME, config.ARCHER_PASSWORD)

    try:
        logging.info("Logging in to Archer...")
        service.login()
        logging.info("Login successful.")

        for index, row in data.iterrows():
            field_name = row["Field Name"]
            description = row["Description"]
            field_type = row["Type"]

            logging.info(f"Creating field: {field_name}")
            service.create_field(field_name, description, field_type)
            logging.info(f"Field '{field_name}' created successfully.")

    except Exception as e:
        logging.error(f"An error occurred: {e}", exc_info=True)
    finally:
        logging.info("Closing browser...")
        service.close()
        logging.info("Browser closed.")

if __name__ == "__main__":
    main()
