    
def only_allow_integers(P):
    """
    'P' is the proposed text if the keypress is allowed.
    Return True to let the character type, False to block it entirely.
    """
    # Allow the box to be empty or start with a negative sign
    if P == "" or P == "-":
        return True
    
    # Try converting the proposed string to an integer
    try:
        int(P)
        return True
    except ValueError:
        return False # Blocks letters, decimals, and special characters
    