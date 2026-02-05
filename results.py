def get_verdict(score):
    if score<30:
        return "You're too innocent"
    elif score<70:
        return "Not so innocent"
    else:
        return "Not innocent at all"
    
