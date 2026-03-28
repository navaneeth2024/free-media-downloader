def check_conversion_needed(options):
    if options["type"] == "audio":
        if options["format"] == "mp3":
            return True  # always convert
        return False  # m4a usually direct

    if options["type"] == "video":
        if options["format"] == "h264":
            return False  # assume available for now
        return True  # h265 usually needs conversion

    return True