from downloader.format_checker import check_conversion_needed
from downloader.processor import download, convert, finalize

def process_download(url, options):
    print("\nFetching info...\n")

    needs_conversion = check_conversion_needed(options)

    print("Selected:")
    print(options)

    if needs_conversion:
        print("\n⏳ Conversion required")
    else:
        print("\n⚡ Direct download")

    download(url)

    if needs_conversion:
        convert(options)

    filename = options["name"] if options["name"] else "output"
    ext = options["format"] if options["type"] == "audio" else "mp4"

    finalize(f"{filename}.{ext}")