from downloader.prompts import get_user_inputs
from downloader.core import process_download

def main():
    print("=== Link Downloader ===\n")

    url, options = get_user_inputs()
    process_download(url, options)

if __name__ == "__main__":
    main()