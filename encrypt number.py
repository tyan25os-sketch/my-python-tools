def encrypt(number_str, shift):
    result = ""
    for ch in number_str:
        encrypted = (int(ch) + shift) % 10
        result += str(encrypted)
    return result

# テスト
print(encrypt("1234", 2)) # → 3456