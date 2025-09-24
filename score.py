_score = 0

def reset():
    global _score
    _score = 0

def add(points=1):
    global _score
    _score += points

def get():
    return _score
