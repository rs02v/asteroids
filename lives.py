_lives = 3

def reset():
    global _lives
    _lives = 3

def dec():
    global _lives
    _lives -= 1

def get():
    return _lives
