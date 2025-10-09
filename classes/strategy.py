"""

Variable behavior

"""

def computer_price_normal(value: float):
    return value

def computer_price_happy_hour(value: float):
    return value * 0.5



"""

Fixed Strategy (fixed behavior)

"""
def bronzePriceStrategy(value: float):
    computer_price_normal(value=value)

def silverPriceStrategy(value: float):
    return 0.9*value

def goldPriceStrategy(value: float):
    return 0.8*value

