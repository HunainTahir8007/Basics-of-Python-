
def convert_case(text, mode):
    modes = {
        "upper": str.upper,
        "lower": str.lower,
        "title": str.title,
        "capitalize": str.capitalize,
        "swapcase": str.swapcase,
    }
    if mode not in modes:
        raise ValueError(f"Invalid case mode '{mode}'.")
    return modes[mode](text)

my = convert_case("hello to the world" , "upper")
print(my)