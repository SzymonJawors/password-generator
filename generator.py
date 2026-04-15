import secrets
import string
import math


def calculate_entropy(length, pool_size):
    if pool_size == 0:
        return 0
    
    return math.log2(pool_size**length)


def generate_password(length=16, use_digits=True, use_special=True):
    chars = string.ascii_letters
    pool_size = len(string.ascii_letters)
    
    if use_digits:
        chars += string.digits
        pool_size +=10
    if use_special:
        chars += string.punctuation
        pool_size += len(string.punctuation)
        
        
    password = ''.join(secrets.choice(chars) for _ in range(length))
    entropy = calculate_entropy(length, pool_size)
    
    return password, entropy


def main():
    try:
        length = int(input("Password lenght: "))
        
        pwd, ent = generate_password(length)
        
        print(f"\nYour password: {pwd}")
        print(f"Entropy: {ent:.2f} bits")
        
        if ent < 40:
            print("Weak password")
        elif ent < 40:
            print("Mid password")
        else:
            print("Strong password")
    
    except ValueError:
        print("Length should be a number")
        
        
if __name__ == "__main__":
    main()
        
        
        