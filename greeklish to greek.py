
import os

# Folder where the script is located
folder = os.path.dirname(os.path.abspath(__file__))

mapping = {
    'th': 'θ', 'ch': 'χ', 'ps': 'ψ',
    'ou': 'ου', 'ai': 'αι', 'ei': 'ει',
    'oi': 'οι', 'mp': 'μπ', 'nt': 'ντ',
    'gk': 'γκ', 'ks': 'ξ',
    'a': 'α', 'b': 'μπ', 'c': 'κ',
    'd': 'δ', 'e': 'ε', 'f': 'φ',
    'g': 'γ', 'h': 'χ', 'i': 'ι',
    'j': 'τζ', 'k': 'κ', 'l': 'λ',
    'm': 'μ', 'n': 'ν', 'o': 'ο',
    'p': 'π', 'r': 'ρ', 's': 'σ',
    't': 'τ', 'u': 'υ', 'v': 'β',
    'w': 'ω', 'x': 'ξ', 'y': 'υ',
    'z': 'ζ', 'v': 'β'
}

def convert(text):
    result = ""
    i = 0

    while i < len(text):
        pair = text[i:i+2].lower()

        if pair in mapping:
            converted = mapping[pair]
            if text[i].isupper():
                converted = converted[0].upper() + converted[1:]
            result += converted
            i += 2
        elif text[i].lower() in mapping:
            converted = mapping[text[i].lower()]
            result += converted.upper() if text[i].isupper() else converted
            i += 1
        else:
            result += text[i]
            i += 1

    return result

for filename in os.listdir(folder):
    old_path = os.path.join(folder, filename)

    if not os.path.isfile(old_path):
        continue

    name, ext = os.path.splitext(filename)
    new_name = convert(name) + ext
    new_path = os.path.join(folder, new_name)

    if old_path != new_path and not os.path.exists(new_path):
        os.rename(old_path, new_path)
        print(f"{filename} -> {new_name}")

print("Done!")
