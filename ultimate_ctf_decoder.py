#!/usr/bin/env python3
"""A lightweight CLI utility for decoding common CTF encodings, ciphers, and hashes."""

import argparse
import base64
import binascii
import codecs
import hashlib
import re
import urllib.parse


def print_menu():
    print("\n" + "=" * 45)
    print("        ⚡ THE ULTIMATE CTF DECODER ⚡")
    print("=" * 45)
    print(" [1] Encodings & Representations")
    print("     - hex      - base64    - base32")
    print("     - base85   - binary    - decimal")
    print(" [2] Classical Ciphers")
    print("     - rot13    - rot47     - atbash")
    print("     - caesar (Brute-forces all 25 shifts!)")
    print(" [3] Web & Utility")
    print("     - url (URL / Percent decoding)")
    print(" [4] Cryptographic Hashes (One-Way)")
    print("     - md5      - sha1      - sha256\n")


def decode_data(data, format_name):
    format_name = format_name.lower().strip()

    # --- ENCODINGS ---
    if format_name == "hex":
        data = data.lower().replace("0x", "").replace(" ", "").replace(":", "")
        return binascii.unhexlify(data).decode("utf-8", errors="ignore")

    elif format_name == "base64":
        data += "=" * ((4 - len(data) % 4) % 4)
        return base64.b64decode(data.encode()).decode("utf-8", errors="ignore")

    elif format_name == "base32":
        data += "=" * ((8 - len(data) % 8) % 8)
        return base64.b32decode(data.encode()).decode("utf-8", errors="ignore")

    elif format_name == "base85":
        return base64.b85decode(data.encode()).decode("utf-8", errors="ignore")

    elif format_name == "binary":
        data = data.replace(" ", "").replace("0b", "")
        byte_list = [int(data[i : i + 8], 2) for i in range(0, len(data), 8)]
        return bytes(byte_list).decode("utf-8", errors="ignore")

    elif format_name == "decimal":
        numbers = [n for n in re.split(r"[,\s]+", data.strip()) if n]
        return "".join(chr(int(n)) for n in numbers)

    # --- WEB ---
    elif format_name == "url":
        return urllib.parse.unquote_plus(data)

    # --- CIPHERS ---
    elif format_name == "rot13":
        return codecs.decode(data, "rot_13")

    elif format_name == "rot47":
        decoded = []
        for char in data:
            o = ord(char)
            if 33 <= o <= 126:
                decoded.append(chr(33 + ((o - 33 + 47) % 94)))
            else:
                decoded.append(char)
        return "".join(decoded)

    elif format_name == "atbash":
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        reversed_alphabet = alphabet[::-1]
        lookup = str.maketrans(
            alphabet + alphabet.upper(),
            reversed_alphabet + reversed_alphabet.upper(),
        )
        return data.translate(lookup)

    elif format_name == "caesar":
        results = ["\n--- Caesar Cipher Brute Force Results ---"]
        for shift in range(1, 26):
            shifted_text = []
            for char in data:
                if char.isalpha():
                    start = ord("A") if char.isupper() else ord("a")
                    shifted_text.append(
                        chr(start + (ord(char) - start - shift) % 26)
                    )
                else:
                    shifted_text.append(char)
            results.append(f"Shift {shift:02d}: {''.join(shifted_text)}")
        return "\n".join(results)

    # --- HASHES ---
    elif format_name == "md5":
        return f"MD5 Hash: {hashlib.md5(data.encode()).hexdigest()}"

    elif format_name == "sha1":
        return f"SHA1 Hash: {hashlib.sha1(data.encode()).hexdigest()}"

    elif format_name == "sha256":
        return f"SHA256 Hash: {hashlib.sha256(data.encode()).hexdigest()}"

    else:
        return f"[!] Error: Format '{format_name}' is not supported."


def main():
    parser = argparse.ArgumentParser(description="Ultimate CTF Decoder")
    parser.add_argument("-d", "--data", help="Input string to decode/hash")
    parser.add_argument("-f", "--format", help="Format name (e.g., base64, hex, rot13)")
    args = parser.parse_args()

    # CLI mode
    if args.data and args.format:
        try:
            print(decode_data(args.data, args.format))
        except Exception as e:
            print(f"[!] Error decoding data: {e}")
        return

    # Interactive mode
    print_menu()
    while True:
        user_data = input("Your Data (or 'q' to quit): ").strip()
        if user_data.lower() in ("q", "quit", "exit"):
            break
        user_format = input("Format Name: ").strip().lower()

        try:
            result = decode_data(user_data, user_format)
            print(f"\n[+] Output:\n{result}\n")
        except Exception as e:
            print(f"\n[!] Error decoding data: {e}\n")


if __name__ == "__main__":
    main()
