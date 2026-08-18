import random
import string

ALPHABET = string.ascii_uppercase
BLOCK_SIZE = 4


def generate_key():
    """Generate a random key for the Shift-Permutation Cipher."""
    shift = random.randint(1, 25)
    step = random.randint(1, 25)

    permutation = list(range(BLOCK_SIZE))
    random.shuffle(permutation)

    return {
        "shift": shift,
        "step": step,
        "permutation": permutation
    }


def inverse_permutation(permutation):
    """Return the inverse of a permutation."""
    inverse = [0] * len(permutation)

    for i, value in enumerate(permutation):
        inverse[value] = i

    return inverse


def shift_letter(letter, shift):
    """Shift a letter by a given amount."""
    value = ALPHABET.index(letter.upper())
    new_value = (value + shift) % 26

    result = ALPHABET[new_value]

    if letter.islower():
        return result.lower()

    return result


def encrypt(plaintext, key):
    """Encrypt plaintext using the generated key."""

    # Step 1: Position-dependent substitution
    substituted = []
    position = 0

    for char in plaintext:
        if char.isalpha():
            shift = key["shift"] + position * key["step"]
            substituted.append(shift_letter(char, shift))
            position += 1
        else:
            substituted.append(char)

    # Step 2: Permutation
    encrypted = []
    i = 0

    while i < len(substituted):
        block = substituted[i:i + BLOCK_SIZE]

        if len(block) == BLOCK_SIZE and all(c.isalpha() for c in block):
            for index in key["permutation"]:
                encrypted.append(block[index])
        else:
            encrypted.extend(block)

        i += BLOCK_SIZE

    return "".join(encrypted)


def decrypt(ciphertext, key):
    """Decrypt ciphertext using the same key."""

    # Step 1: Reverse the permutation
    inverse = inverse_permutation(key["permutation"])

    restored = []
    i = 0

    while i < len(ciphertext):
        block = list(ciphertext[i:i + BLOCK_SIZE])

        if len(block) == BLOCK_SIZE and all(c.isalpha() for c in block):
            for index in inverse:
                restored.append(block[index])
        else:
            restored.extend(block)

        i += BLOCK_SIZE

    # Step 2: Reverse the substitution
    plaintext = []
    position = 0

    for char in restored:
        if char.isalpha():
            shift = key["shift"] + position * key["step"]
            plaintext.append(shift_letter(char, -shift))
            position += 1
        else:
            plaintext.append(char)

    return "".join(plaintext)


def main():
    keys = []

    while True:
        print("\n==============================")
        print("  Shift-Permutation Cipher")
        print("==============================")
        print("1. Generate Key")
        print("2. Encrypt Message")
        print("3. Decrypt Message")
        print("4. Show Generated Keys")
        print("5. Exit")

        choice = input("\nChoose an option: ")

        # Generate a key
        if choice == "1":
            key = generate_key()
            keys.append(key)

            print("\nNew key generated:")
            print(key)

        # Encrypt
        elif choice == "2":
            if not keys:
                print("\nPlease generate a key first.")
                continue

            print("\nAvailable keys:")

            for i, key in enumerate(keys):
                print(f"{i}: {key}")

            try:
                key_number = int(input("\nSelect key number: "))

                if key_number < 0 or key_number >= len(keys):
                    print("Invalid key number.")
                    continue

                plaintext = input("Enter plaintext: ")

                ciphertext = encrypt(
                    plaintext,
                    keys[key_number]
                )

                print("\nEncrypted message:")
                print(ciphertext)

            except ValueError:
                print("Please enter a valid number.")

        # Decrypt
        elif choice == "3":
            if not keys:
                print("\nPlease generate a key first.")
                continue

            print("\nAvailable keys:")

            for i, key in enumerate(keys):
                print(f"{i}: {key}")

            try:
                key_number = int(input("\nSelect key number: "))

                if key_number < 0 or key_number >= len(keys):
                    print("Invalid key number.")
                    continue

                ciphertext = input("Enter ciphertext: ")

                plaintext = decrypt(
                    ciphertext,
                    keys[key_number]
                )

                print("\nDecrypted message:")
                print(plaintext)

            except ValueError:
                print("Please enter a valid number.")

        # Show keys
        elif choice == "4":
            if not keys:
                print("\nNo keys have been generated.")
            else:
                print("\nGenerated Keys:")

                for i, key in enumerate(keys):
                    print(f"Key {i}: {key}")

        # Exit
        elif choice == "5":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid option. Please try again.")


if __name__ == "__main__":
    main()