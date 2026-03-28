def get_user_inputs():
    url = input("Enter URL: ").strip()

    print("\nSelect type:")
    print("1. Video")
    print("2. Audio")
    t = input("> ").strip()

    if t == "1":
        media_type = "video"

        print("\nSelect format:")
        print("1. MP4 (H.264) - Compatible")
        print("2. MP4 (H.265) - Smaller")
        f = input("> ").strip()
        format_choice = "h264" if f == "1" else "h265"

        print("\nSelect quality:")
        print("1. 360p\n2. 480p\n3. 720p\n4. 1080p")
        q_map = {"1": "360", "2": "480", "3": "720", "4": "1080"}
        quality = q_map.get(input("> ").strip(), "720")

    else:
        media_type = "audio"

        print("\nSelect format:")
        print("1. MP3")
        print("2. M4A")
        f = input("> ").strip()
        format_choice = "mp3" if f == "1" else "m4a"

        print("\nSelect quality:")
        print("1. 64\n2. 128\n3. 192\n4. 320")
        q_map = {"1": "64", "2": "128", "3": "192", "4": "320"}
        quality = q_map.get(input("> ").strip(), "192")

    name = input("\nEnter file name (optional): ").strip()

    options = {
        "type": media_type,
        "format": format_choice,
        "quality": quality,
        "name": name
    }

    return url, options