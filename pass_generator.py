import secrets
import string

def generate_secure_password(length=16):
    """Generates a cryptographically secure password."""
    
    # Define the characters we want to use (A-Z, a-z, 0-9, and symbols like !@#$)
    alphabet = string.ascii_letters + string.digits + string.punctuation
    
    # Use the 'secrets' module to securely select random characters
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    
    return password

if __name__ == "__main__":
    print("===================================")
    print("   Secure Password Generator Tool  ")
    print("===================================")
    
    # Generate and print a 16-character password
    secure_pass = generate_secure_password(16)
    print(f"Your new secure password is: {secure_pass}")
    print("===================================")