#!/usr/bin/python3
import sys

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        print("USAGE")
        print("    ./107transfer [num den]+")
        print("\n")
        print("DESCRIPTION")
        print("    num     polynomial numerator defined by its coefficients")
        print("    den     polynomial denominator defined by its coefficients")
        sys.exit(0)
    nb_args = len(sys.argv) - 1
    if  nb_args < 2 or nb_args % 2 != 0:
        sys.exit(84)

if __name__ == "__main__":
    main()
