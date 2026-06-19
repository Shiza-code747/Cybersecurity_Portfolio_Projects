import re
import hashlib

def check_password_strength(password):

    score = 0
    feedback = []

    
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("- Password lenght must consist of 8 characters.")

    
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("- Use atleast one Uppercase(A-Z) .")

    
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("- Use atleast one lowercase (a-z).")

  
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("- Use atleast One number (0-9)")

    
    if re.search(r"[!@#$%^&*(),.?\":{}|<> ]", password):
        score += 1
    else:
        feedback.append("- Use atleast one special character ( @, #, $, !) .")

    
    print("\n--- Security Analysis Report ---")
    if score == 5:
        print("Strength: VERY STRONG ")
        print("Your Password is protected from Brute Force.")
    elif score == 4:
        print("Strength: STRONG ")
    elif score == 3:
        print("Strength: MEDIUM ")
    else:
        print("Strength: WEAK ")

    
    if feedback:
        print("\nPassword ko behtar banane ke liye suggestions:")
        for tip in feedback:
            print(tip)

    password_bytes = password.encode('utf-8') 
    hash_object = hashlib.sha256(password_bytes) 
    password_hash = hash_object.hexdigest() 
    
    print("\n--- Database Security View ---")
    print(f"Asli Password: {password}")
    print(f"SHA-256 Hash (Saved in Database):\n {password_hash}")     


print("=== CyberSecurity Password Strength Analyzer ===")
user_password = input("Enter your password to check strenght: ")
check_password_strength(user_password)