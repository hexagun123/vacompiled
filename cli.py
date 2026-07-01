import argparse
import sys
from pathlib import Path

parser = argparse.ArgumentParser(
    prog='mdparse',
    description='parses a markdown file',
    epilog='should be very easy and problem free')

parser.add_argument('filename')
parser.add_argument('-g','--grammar', action="store_true")
parser.add_argument('-o','--output')

if __name__ == "__main__":
    x = parser.parse_args()
    f_path = Path(x.filename)
    if f_path.exists():   
        file = f_path.read_text(encoding='utf8')
        print(file)
    else:
        print("file not found")
        sys.exit(1)
        
 
 
 
 
 