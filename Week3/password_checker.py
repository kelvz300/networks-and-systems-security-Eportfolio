import re
import math

def analyze_password(password):
    score = 0
    recommendations = []

    # Length check
    length = len(password)

    if length < 8:
        recommendations.append(
            "Password should be at least 8 characters long."
        )
    else:
        score += 20

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 10
    else:
        recommendations.append(
            "Add uppercase letters."
        )

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 10
    else:
        recommendations.append(
            "Add lowercase letters."
        )

    # Number check
    if re.search(r"\d", password):
        score += 10
    else:
        recommendations.append(
            "Add numbers."
        )

    # Special character check
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 10
    else:
        recommendations.append(
            "Add special characters."
        )

    # Common password check
    common_passwords = [
        "password",
        "password123",
        "123456",
        "qwerty",
        "admin",
        "letmein"
    ]

    if password.lower() in common_passwords:
        score -= 30

        recommendations.append(
            "This is a commonly used password."
        )

    # Calculate character pool size
    pool_size = 0

    if re.search(r"[a-z]", password):
        pool_size += 26

    if re.search(r"[A-Z]", password):
        pool_size += 26

    if re.search(r"\d", password):
        pool_size += 10

    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        pool_size += 32

    # Calculate entropy
    entropy = 0

    if pool_size > 0:
        entropy = length * math.log2(pool_size)

    # Entropy scoring
    if entropy >= 60:
        score += 20
    elif entropy >= 40:
        score += 10
    else:
        recommendations.append(
            "Password entropy is low."
        )

    return score, recommendations