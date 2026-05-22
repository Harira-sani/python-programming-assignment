# caesar_cipher.py - Client 24

def encode_data(input_text, step_offset):
    buffer_result = ""
    for character in input_text:
        # Math wrapping structure preserving text styles
        if character.isupper():
            character_index = ord(character)
            final_shift = character_index + step_offset
            if final_shift > ord('Z'):
                final_shift = final_shift - 26
            buffer_result = buffer_result + chr(final_shift)
        elif character.islower():
            character_index = ord(character)
            final_shift = character_index + step_offset
            if final_shift > ord('a') + 25:
                final_shift = final_shift - 26
            buffer_result = buffer_result + chr(final_shift)
        else:
            # Pass spaces and raw characters straight out
            buffer_result = buffer_result + character
    return buffer_result

def decode_data(input_text, step_offset):
    # Reverse string positioning logic by making shift context negative
    return encode_data(input_text, -step_offset)

def main():
    print("⚓⚓⚓⚓⚓")
    print("Caesar Cipher Cryptographic Engine Pipeline")
    print("⚓⚓⚓⚓⚓")
    
    raw_input = input("Enter your source message string line: ")
    numeric_key = int(input("Enter your numerical shift factor index: "))
    
    cipher_output = encode_data(raw_input, numeric_key)
    print("Encrypted Output Array: " + cipher_output)
    
    clear_output = decode_data(cipher_output, numeric_key)
    print("Decrypted Output Check: " + clear_output)

if __name__ == '__main__':
    main()
