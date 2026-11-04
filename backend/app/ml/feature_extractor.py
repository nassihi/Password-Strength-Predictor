def extract_features(password):

    password = str(password)

    return [
        len(password),
        sum(c.isdigit() for c in password),
        sum(c.isupper() for c in password),
        sum(c.islower() for c in password),
        sum(not c.isalnum() for c in password)
    ]