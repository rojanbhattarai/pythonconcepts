url = "https://example.com"

match url:
    case u if u.startswith("https://"):
        print("Secure HTTPS connection")
    case u if u.startswith("http://"):
        print("Insecure HTTP connection")
    case _:
        print("Unknown or unsupported protocol")
