import argparse
import sys
from pathlib import Path

parser = argparse.ArgumentParser(
    prog='mdparse',
    description='parses a markdown file',
    epilog='should be very easy and problem free')

parser.add_argument('filename')
parser.add_argument('-g','--grammar', action="store_true", help="check for grammar errors")
parser.add_argument('-c','--count', action="store_true", help="count the file statistics")

def display():
    print("----------")
    print("Lines: ", len(file.splitlines()))
    print("Words: ", len(file.split()))
    print("Characters: ", len(file))
    print("----------")

if __name__ == "__main__":
    x = parser.parse_args()
    f_path = Path(x.filename)
    if f_path.exists():   
        file = f_path.read_text(encoding='utf8')
        if x.count:
            display()
    else:
        print("file not found")
        sys.exit(1)
        
 
 
 
 
 