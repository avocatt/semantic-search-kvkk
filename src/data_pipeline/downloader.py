import os
import requests
import urllib3

# Disable SSL warning when we bypass certificate verification
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Configuration for KVKK Law No. 6698
LAW_NUMBER = "6698"
LAW_DOC_URL_TEMPLATE = "https://www.mevzuat.gov.tr/MevzuatMetin/1.5.{law_number}.doc"
LAW_6698_DOC_URL = LAW_DOC_URL_TEMPLATE.format(law_number=LAW_NUMBER)

# Project root directory (assuming this script is in src/data_pipeline/)
PROJECT_ROOT = os.path.abspath(os.path.join(
    os.path.dirname(__file__), "..", ".."))

OUTPUT_DIR_RAW = os.path.join(PROJECT_ROOT, "data", "raw")
OUTPUT_FILENAME = f"kvkk_law_no_{LAW_NUMBER}.doc"
OUTPUT_FILE_PATH = os.path.join(OUTPUT_DIR_RAW, OUTPUT_FILENAME)


def download_file(url: str, output_path: str, description: str = "file"):
    """
    Downloads a file from a given URL and saves it to the specified output path.

    Args:
        url (str): The URL to download the file from.
        output_path (str): The path (including filename) to save the downloaded file.
        description (str): A short description of the file being downloaded (for logging).

    Returns:
        bool: True if download was successful, False otherwise.
    """
    print(f"Attempting to download {description} from: {url}")

    # Ensure the output directory exists
    output_dir = os.path.dirname(output_path)
    os.makedirs(output_dir, exist_ok=True)
    print(f"Output directory '{os.path.abspath(output_dir)}' ensured.")

    try:
        # Some government websites may have SSL certificate issues and require proper headers
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'tr-TR,tr;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
        response = requests.get(
            url, stream=True, timeout=60, verify=False, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        print(
            f"Successfully downloaded '{os.path.basename(output_path)}' to '{os.path.abspath(output_path)}'")
        return True

    except requests.exceptions.RequestException as e:
        print(f"Error downloading {description} from {url}: {e}")
        return False
    except IOError as e:
        print(f"Error writing {description} to disk at {output_path}: {e}")
        return False


def download_kvkk_law_6698():
    """
    Downloads the KVKK Law No. 6698 (Word document).
    """
    return download_file(
        url=LAW_6698_DOC_URL,
        output_path=OUTPUT_FILE_PATH,
        description="KVKK Law No. 6698 (.doc)"
    )


if __name__ == "__main__":
    print("Starting KVKK Law No. 6698 download process...")
    if download_kvkk_law_6698():
        print("KVKK Law No. 6698 download complete.")
    else:
        print("KVKK Law No. 6698 download failed. Please check the console for errors.")
