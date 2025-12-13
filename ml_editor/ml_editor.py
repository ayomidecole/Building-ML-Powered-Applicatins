import argparse
import logging
import sys

def parse_arguments():
    """
    Parse the arguments passed to the script.
    Args:
        text (str): The text to be edited.
    Returns:
        str: The input text.
    """
    parser = argparse.ArgumentParser(description='Receive the text to be edited')
    parser.add_argument('text', metavar='input text', type=str)
    args = parser.parse_args()
    return args.text

if __name__ == '__main__':
    input_text = parse_arguments()
    print(input_text)
    