import yaml
import logging
import numpy as np
import sys

# set up basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_config(config_path='config.yaml'):
    try:
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
            logging.info(f"Configuration loaded from {config_path}")
            return config
    except FileNotFoundError:
        logging.error(f"Configuration file not found: {config_path}")
        sys.exit(1)
    except yaml.YAMLError as e:
        logging.error(f"Error parsing YAML file: {e}. Exiting.")
        sys.exit(1)

def calculate_average(data_list):
    if not data_list:
        logging.warning("Input list is empty. Returning 0")
        return 0
    try:
        data_array = np.array(data_list, dtype=float)
        average = np.mean(data_array)
        return average
    except (ValueError, TypeError):
        logging.error("Input data contains non-numeric values")
        return None

def main():
    config = load_config()
    
    # Check if config has the required structure
    if config and 'data' in config and 'sample_data' in config['data']:
        data_to_process = config['data']['sample_data']
        logging.info(f"Processing data sample of size {len(data_to_process)}")

        if 'numpy' in sys.modules:
            logging.info("Using NumPy for high-performance calculation.")

        # Fixed the typo in the function call below
        avg = calculate_average(data_to_process)

        if avg is not None:
            print("-" * 30)
            print(f"Calculated Average (NumPy): {avg:.4f}")
            print("-" * 30)
        else:
            logging.error("Could not calculate average due to data error.")
    else:
        logging.error("Missing required 'data' or 'sample_data' in config file.")

if __name__ == "__main__":
    main()
