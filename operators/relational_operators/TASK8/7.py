c_pattern = "123"
c_fingerprint = "yes"

pattern = input("Enter unlock pattern: ")

if pattern == c_pattern:
    fingerprint = input("Fingerprint match?: ")
    if fingerprint.lower() == c_fingerprint:
        print("Phone unlocked")
    else:
        print("Fingerprint mismatch")
else:
    print("Wrong pattern")
