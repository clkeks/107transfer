#!/usr/bin/python3
import sys

def parse_polynomial(poly_str):
    parts = poly_str.split("*")
    for p in parts:
        if p == "":
            sys.exit(84)
    coeffs = []
    for p in parts:
        try:
            coeffs.append(float(p))
        except:
            sys.exit(84)
    return coeffs

def multiply_polynomial(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i in range(len(p)):
        for j in range(len(q)):
            result[i + j] += p[i] * q[j]
    return result

def step_polynomial(total_num, total_den):
    step_size = 0.001
    for step in range(1001):
        x_value = step * step_size
        val_num = 0
        for coeff in reversed(total_num):
            val_num = val_num * x_value + coeff
        val_den = 0
        for coeff in reversed(total_den):
            val_den = val_den * x_value + coeff
        if val_den == 0:
            sys.exit(84)
        res = val_num / val_den
        print(f"{x_value:.3f} -> {res:.5f}")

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
    polynomials = []
    for i in range(1, len(sys.argv), 2):
        num = parse_polynomial(sys.argv[i])
        den = parse_polynomial(sys.argv[i+1])
        polynomials.append((num, den))
    total_num = [1]
    total_den = [1]
    for num, den in polynomials:
        total_num = multiply_polynomial(total_num, num)
        total_den = multiply_polynomial(total_den, den)
    step_polynomial(total_num, total_den)
    
if __name__ == "__main__":
    main()
