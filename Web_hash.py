import streamlit as st
import hashlib

def hash_sha256(plaintext):
    """Hashes the plaintext using SHA-256"""
    encoded = plaintext.encode()
    hash_obj = hashlib.sha256(encoded)
    return hash_obj.hexdigest()

def verify_sha256(plaintext, hash_value):
    """Verifies if the hash of the plaintext matches the given hash"""
    return hash_sha256(plaintext) == hash_value

def main():
    st.title("🔐 SHA-256 Hash Cryptography Tool")

    mode = st.radio("Select an option:", ("Encode (Hash plaintext)", "Verify (Compare plaintext with hash)"))

    if mode == "Encode (Hash plaintext)":
        plaintext = st.text_input("Enter plaintext to hash:")
        if plaintext:
            hashed = hash_sha256(plaintext)
            st.success("SHA-256 Hash:")
            st.code(hashed, language='text')

    elif mode == "Verify (Compare plaintext with hash)":
        plaintext = st.text_input("Enter plaintext:")
        hash_input = st.text_input("Enter SHA-256 hash to verify against:")

        if plaintext and hash_input:
            if verify_sha256(plaintext, hash_input):
                st.success("✅ Match: The plaintext corresponds to the hash.")
            else:
                st.error("❌ No match: The plaintext does not match the hash.")

if __name__ == "__main__":
    main()
