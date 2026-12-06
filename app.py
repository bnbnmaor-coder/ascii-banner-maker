"""Turn text into ASCII art."""
import sys
import pyfiglet


def make_banner(text):
    """PARAM: a text;  RETURN: the text as ASCII art;  Raises ValueError if text is empty. """
    if not text.strip():
        raise ValueError("Text must not be empty")
    else:
        return pyfiglet.figlet_format(text)


def main(args):
    '''Run the tool return an ecit code '''
    if not args:
        print("Usage: python app.py <text>")
        return 1
    print(make_banner(" ".join(args)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
