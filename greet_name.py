"""Display a personalized greeting for a given name."""

import sys


def greet(name):
    """Return a greeting for the given name."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Name must not be empty.")
    return f"Hello, {clean_name}!"


def main(argv=None):
    """Print a greeting using the name from the command line or input."""
    args = sys.argv[1:] if argv is None else argv
    name = " ".join(args) if args else input("Enter your name: ")
    print(greet(name))


if __name__ == "__main__":
    main()
