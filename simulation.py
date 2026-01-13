import random

def floatToPercent(value):
    return f"{value:.2%}"

def simulate2Roll(x):
    dice = [0,0,0,0,0]
    for i in range(5):
        dice[i] = random.randint(1,6)

    if 6 in dice:
        dice.remove(6)
        if 5 in dice:
            dice.remove(5)
            if 4 in dice:
                dice.remove(4)
                if dice[0] + dice[1] >= x:
                    return True
            
    for i in range(len(dice)):
        dice[i] = random.randint(1,6)

    if len(dice) == 5:
        if 6 in dice and 5 in dice and 4 in dice:
            dice.remove(6)
            dice.remove(5)
            dice.remove(4)
            if dice[0] + dice[1] >= x:
                return True
            
        return False
            
    if len(dice) == 4:
        if 5 in dice and 4 in dice:
            dice.remove(5)
            dice.remove(4)
            if dice[0] + dice[1] >= x:
                return True

        return False
    
    if len(dice) == 3:
        if 4 in dice:
            dice.remove(4)
            if dice[0] + dice[1] >= x:
                return True

        return False
    
    if len(dice) == 2:
        if dice[0] + dice[1] >= x:
            return True

        return False


def simulate3Roll(x):
    dice = [0,0,0,0,0]
    for i in range(5):
        dice[i] = random.randint(1,6)

    if 6 in dice:
        dice.remove(6)
        if 5 in dice:
            dice.remove(5)
            if 4 in dice:
                dice.remove(4)
                if dice[0] + dice[1] >= x:
                    return True
            
    for i in range(len(dice)):
        dice[i] = random.randint(1,6)

    if len(dice) == 5:
        if 6 in dice:
            dice.remove(6)
            if 5 in dice:
                dice.remove(5)
                if 4 in dice:
                    dice.remove(4)
                    if dice[0] + dice[1] >= x:
                        return True
    elif len(dice) == 4:
        if 5 in dice:
            dice.remove(5)
            if 4 in dice:
                dice.remove(4)
                if dice[0] + dice[1] >= x:
                    return True
    elif len(dice) == 3:
        if 4 in dice:
            dice.remove(4)
            if dice[0] + dice[1] >= x:
                return True
    else:
        if dice[0] + dice[1] >= x:
            return True

    for i in range(len(dice)):
        dice[i] = random.randint(1,6)

    if len(dice) == 5:
        if 6 in dice and 5 in dice and 4 in dice:
            dice.remove(6)
            dice.remove(5)
            dice.remove(4)
            if dice[0] + dice[1] >= x:
                return True
            
        return False
            
    if len(dice) == 4:
        if 5 in dice and 4 in dice:
            dice.remove(5)
            dice.remove(4)
            if dice[0] + dice[1] >= x:
                return True

        return False
    
    if len(dice) == 3:
        if 4 in dice:
            dice.remove(4)
            if dice[0] + dice[1] >= x:
                return True

        return False
    
    if len(dice) == 2:
        if dice[0] + dice[1] >= x:
            return True

        return False

for j in range(2,13):
    count = 0
    for i in range(100000):
        if simulate3Roll(j):
            count += 1

    print(count/100000)