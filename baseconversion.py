from mpmath import *

def get_constants():
    mp.dps = 100
    
    pi = str(mp.pi)
    e = str(mp.e)
    phi = str(mp.phi)
    euler = str(mp.euler)
    catalan = str(mp.catalan)
    apery = str(mp.apery)
    khinchin = str(mp.khinchin)
    glaisher = str(mp.glaisher)
    mertens = str(mp.mertens)
    twinprime_const = str(mp.twinprime)
    sqrt2 = str(sqrt(2))
    ln2 = str(log(2))
    zeta2 = str(zeta(2))
    zeta5 = str(zeta(5))
    zeta7 = str(zeta(7))
    zeta9 = str(zeta(9))
    zeta11 = str(zeta(11))
    zeta13 = str(zeta(13))
    
    return {"pi":pi, 
            "e": e, 
            "phi":phi, 
            "euler":euler, 
            "catalan":catalan, 
            "apery":apery, 
            "khinchin":khinchin, 
            "glaisher":glaisher, 
            "mertens":mertens, 
            "twinprime":twinprime_const, 
            "sqrt(2)": sqrt2, 
            "ln(2)": ln2, 
            "zeta(2)": zeta2, 
            "zeta(5)": zeta5, 
            "zeta(7)": zeta7, 
            "zeta(9)": zeta9, 
            "zeta(11)": zeta11, 
            "zeta(13)": zeta13
            }



def is_valid(decimal_number):
    digits = decimal_number.replace(".", "", 1) # replace at most one decimal point
    return digits.isascii() and digits.isdigit()

def is_integer(decimal_number):
    return decimal_number.count(".") == 0
    

# converts string decimal_number to base
def convert_to_base(decimal_number, base):
    if not is_valid(decimal_number):
        return "-- invalid input --"
    value = mpf(decimal_number)
    integer_part = int(floor(value, prec=0))
    if is_integer(decimal_number):
        return convert_integer_part_to_base(integer_part, base) 
    fractional_part = frac(value)
    fractional_digits = len(decimal_number.partition(".")[2])
    return convert_integer_part_to_base(integer_part, base) + "." + convert_fractional_part_to_base(fractional_part, fractional_digits, base)

def convert_integer_part_to_base(integer_part, base):
    if integer_part == 0:
        return "0"

    digits = []
    while integer_part > 0:
        integer_part, remainder = divmod(integer_part, base)
        digits.append(remainder)

    digits.reverse()
    return "-".join(map(str,digits))

def convert_fractional_part_to_base(fractional_part, fractional_digits, base):
    base = mpf(base)
    steps = int(fractional_digits*log(10)/log(base))
    digits = []
    for i in range(steps):
        result = fmul(fractional_part,base, exact=True)
        digit = int(floor(result, prec=0))
        fractional_part = frac(result)
        
        digits.append(digit)
    return "-".join(map(str,digits))