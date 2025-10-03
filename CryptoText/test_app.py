#!/usr/bin/env python3
"""
Simple test script for CryptoText application
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import encrypt_text, decrypt_text, caesar_cipher, rot13

def test_caesar_cipher():
    """Test Caesar cipher functionality"""
    print("Testing Caesar Cipher...")
    
    # Test encryption
    original = "Hello World"
    encrypted = caesar_cipher(original, 3)
    decrypted = caesar_cipher(encrypted, 3, decrypt=True)
    
    print(f"Original: {original}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    
    assert original == decrypted, "Caesar cipher test failed!"
    print("✅ Caesar cipher test passed!")

def test_rot13():
    """Test ROT13 functionality"""
    print("\nTesting ROT13...")
    
    original = "Hello World"
    encrypted = rot13(original)
    decrypted = rot13(encrypted)  # ROT13 is symmetric
    
    print(f"Original: {original}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    
    assert original == decrypted, "ROT13 test failed!"
    print("✅ ROT13 test passed!")

def test_encrypt_decrypt_functions():
    """Test the main encrypt/decrypt functions"""
    print("\nTesting encrypt/decrypt functions...")
    
    test_cases = [
        ("Hello World", "base64"),
        ("Hello World", "rot13"),
        ("Hello World", "caesar", 5),
    ]
    
    for i, case in enumerate(test_cases):
        text = case[0]
        algorithm = case[1]
        shift = case[2] if len(case) > 2 else 3
        
        print(f"\nTest case {i+1}: {algorithm}")
        
        # Test encryption
        encrypt_result = encrypt_text(text, algorithm, shift)
        assert not encrypt_result.get('error'), f"Encryption failed: {encrypt_result.get('error')}"
        
        encrypted_text = encrypt_result['result']
        print(f"Encrypted: {encrypted_text}")
        
        # Test decryption
        decrypt_result = decrypt_text(encrypted_text, algorithm, shift)
        assert not decrypt_result.get('error'), f"Decryption failed: {decrypt_result.get('error')}"
        
        decrypted_text = decrypt_result['result']
        print(f"Decrypted: {decrypted_text}")
        
        assert text == decrypted_text, f"Round-trip test failed for {algorithm}!"
        print(f"✅ {algorithm} test passed!")

def test_error_handling():
    """Test error handling"""
    print("\nTesting error handling...")
    
    # Test empty text
    result = encrypt_text("", "base64")
    assert result.get('error'), "Should return error for empty text"
    print("✅ Empty text error handling passed!")
    
    # Test invalid algorithm
    result = encrypt_text("test", "invalid")
    assert result.get('error'), "Should return error for invalid algorithm"
    print("✅ Invalid algorithm error handling passed!")
    
    # Test invalid shift
    result = encrypt_text("test", "caesar", 0)
    assert result.get('error'), "Should return error for invalid shift"
    print("✅ Invalid shift error handling passed!")

if __name__ == "__main__":
    print("🧪 Running CryptoText Tests...")
    print("=" * 50)
    
    try:
        test_caesar_cipher()
        test_rot13()
        test_encrypt_decrypt_functions()
        test_error_handling()
        
        print("\n" + "=" * 50)
        print("🎉 All tests passed! The application is working correctly.")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        sys.exit(1)
