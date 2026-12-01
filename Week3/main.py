from password_checker import analyze_password

password = input("Enter a password: ")

score, recommendations = analyze_password(password)

print("Score:", score)

if recommendations:
    for item in recommendations:
        print("-", item)
else:
    print("Strong password!")