# ============================================
# PDF Cracker Tool (Manual + Auto Brute Force)
# Author: Gokul
# ============================================

import itertools
import pikepdf
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor


# -------------------------------
# Default Settings
# -------------------------------
CHARSET = "1234567890"   # Numbers only
MIN_LEN = 1              # Minimum length
MAX_LEN = 4              # Maximum length
THREADS = 4              # Parallel threads


# -------------------------------
# Generate Passwords
# -------------------------------
def generate_passwords(chars, min_len, max_len):

    for length in range(min_len, max_len + 1):

        for pwd in itertools.product(chars, repeat=length):

            yield ''.join(pwd)


# -------------------------------
# Try Single Password
# -------------------------------
def try_password(pdf_file, password):

    try:
        with pikepdf.open(pdf_file, password=password):
            return password

    except:
        return None


# -------------------------------
# Main Cracking Function
# -------------------------------
def decrypt_pdf(pdf_file, passwords, total):

    with ThreadPoolExecutor(max_workers=THREADS) as executor:

        futures = [
            executor.submit(try_password, pdf_file, pwd)
            for pwd in passwords
        ]

        for future in tqdm(
            futures,
            total=total,
            desc="Cracking PDF",
            unit="password"
        ):

            result = future.result()

            if result:
                return result

    return None


# -------------------------------
# Main Program
# -------------------------------
def main():

    print("================================")
    print("      PDF Cracker Tool")
    print("================================\n")


    # Manual input
    pdf_file = input("Enter PDF file name (ex: secure.pdf): ")


    print("\n🔍 Starting Brute Force Attack...")
    print("--------------------------------")
    print("Charset    :", CHARSET)
    print("Min Length :", MIN_LEN)
    print("Max Length :", MAX_LEN)
    print("Threads    :", THREADS)
    print("--------------------------------\n")


    # Generate passwords
    passwords = generate_passwords(
        CHARSET,
        MIN_LEN,
        MAX_LEN
    )


    # Count total passwords
    total = sum(
        1 for _ in generate_passwords(
            CHARSET,
            MIN_LEN,
            MAX_LEN
        )
    )


    # Start cracking
    found_password = decrypt_pdf(
        pdf_file,
        passwords,
        total
    )


    # Result
    if found_password:

        print("\n✅ SUCCESS!")
        print("Password Found:", found_password)

    else:

        print("\n❌ FAILED!")
        print("Password Not Found.")


# -------------------------------
# Entry Point
# -------------------------------
if __name__ == "__main__":

    main()
