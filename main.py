FiveDiceSumCDF = {1: 0, 2: 60, 3: 180, 4: 360, 5: 540, 6: 720, 7: 900, 8: 1040, 9: 1130, 10: 1180, 11: 1210, 12: 1230}
FourDiceSumCDF = {1: 0, 2: 12, 3: 36, 4: 72, 5: 108, 6: 144, 7: 192, 8: 232, 9: 262, 10: 278, 11: 290, 12: 302}
ThreeDiceSumCDF = {1: 0, 2: 3, 3: 9, 4: 18, 5: 27, 6: 39, 7: 54, 8: 67, 9: 76, 10: 82, 11: 88, 12: 91}
TwoDiceSumCDF = {1: 0, 2: 1, 3: 3, 4: 6, 5: 10, 6: 15, 7: 21, 8: 26, 9: 30, 10: 33, 11: 35, 12: 36}
OneRollProbabilities = {}
TwoRollProbabilities = {}
ThreeRollProbabilities = {}



def floatToPercent(value):
    return f"{value:.2%}"

def pFunction1Roll(x):
    validOutcomes = 1230 - FiveDiceSumCDF[x-1]
    return validOutcomes / 7776

def pFunction2Roll(x):
    p1 = pFunction1Roll(x)
    p2 = FiveDiceSumCDF[x-1]/7776 * (36 - TwoDiceSumCDF[x-1])/36
    p3 = 55/324 * (91 - ThreeDiceSumCDF[x-1])/216
    p4 = 2101/7776 * (302 - FourDiceSumCDF[x-1])/1296
    p5 = 3125/7776 * pFunction1Roll(x)
    return p1+p2+p3+p4+p5
 
def pFunction3Roll(x):
    p1 = pFunction2Roll(x)
    p2 = FiveDiceSumCDF[x-1]/7776 * TwoDiceSumCDF[x-1]/36 * (36 - TwoDiceSumCDF[x-1])/36
    p3 = 55/324 * ThreeDiceSumCDF[x-1]/216 * (36 - TwoDiceSumCDF[x-1])/36
    p4 = 55/324 * 125/216 * (91 - ThreeDiceSumCDF[x-1])/216
    p5 = 2101/7776 * FourDiceSumCDF[x-1]/1296 * (36 - TwoDiceSumCDF[x-1])/36
    p6 = 2101/7776 * 41/144 * (91 - ThreeDiceSumCDF[x-1])/216
    p7 = 2101/7776 * 625/1296 * (302 - FourDiceSumCDF[x-1])/1296
    p8 = 3125/7776 * pFunction2Roll(x)
    p9 = 3125/7776 * pFunction1Roll(x)
    return p1+p2+p3+p4+p5+p6+p7+p8-p9

def thirdRollOrNot(p, n):
    currentWinProb = winProbability(p, n)
    p1 = 1/36 * winProbability(ThreeRollProbabilities[2], n)
    p2 = 2/36 * winProbability(ThreeRollProbabilities[3], n)
    p3 = 3/36 * winProbability(ThreeRollProbabilities[4], n)
    p4 = 4/36 * winProbability(ThreeRollProbabilities[5], n)
    p5 = 5/36 * winProbability(ThreeRollProbabilities[6], n)
    p6 = 6/36 * winProbability(ThreeRollProbabilities[7], n)
    p7 = 5/36 * winProbability(ThreeRollProbabilities[8], n)
    p8 = 4/36 * winProbability(ThreeRollProbabilities[9], n)
    p9 = 3/36 * winProbability(ThreeRollProbabilities[10], n)
    p10 = 2/36 * winProbability(ThreeRollProbabilities[11], n)
    p11 = 1/36 * winProbability(ThreeRollProbabilities[12], n)
    rollWinProb = p1+p2+p3+p4+p5+p6+p7+p8+p9+p10+p11

    print(f"curr: {currentWinProb}   ifRoll: {rollWinProb}")
    return rollWinProb > currentWinProb

def secondRollOrNot(p, n):
    currentWinProb = winProbability(p, n)
    p1 = 1/36 * secondRollWinProb(TwoRollProbabilities[2], n)
    p2 = 2/36 * secondRollWinProb(TwoRollProbabilities[3], n)
    p3 = 3/36 * secondRollWinProb(TwoRollProbabilities[4], n)
    p4 = 4/36 * secondRollWinProb(TwoRollProbabilities[5], n)
    p5 = 5/36 * secondRollWinProb(TwoRollProbabilities[6], n)
    p6 = 6/36 * secondRollWinProb(TwoRollProbabilities[7], n)
    p7 = 5/36 * secondRollWinProb(TwoRollProbabilities[8], n)
    p8 = 4/36 * secondRollWinProb(TwoRollProbabilities[9], n)
    p9 = 3/36 * secondRollWinProb(TwoRollProbabilities[10], n)
    p10 = 2/36 * secondRollWinProb(TwoRollProbabilities[11], n)
    p11 = 1/36 * secondRollWinProb(TwoRollProbabilities[12], n)
    rollWinProb = p1+p2+p3+p4+p5+p6+p7+p8+p9+p10+p11

    print(f"curr: {currentWinProb}   ifRoll: {rollWinProb}")
    return rollWinProb > currentWinProb

def secondRollWinProb(p, n):
    currentWinProb = winProbability(p, n)
    p1 = 1/36 * winProbability(ThreeRollProbabilities[2], n)
    p2 = 2/36 * winProbability(ThreeRollProbabilities[3], n)
    p3 = 3/36 * winProbability(ThreeRollProbabilities[4], n)
    p4 = 4/36 * winProbability(ThreeRollProbabilities[5], n)
    p5 = 5/36 * winProbability(ThreeRollProbabilities[6], n)
    p6 = 6/36 * winProbability(ThreeRollProbabilities[7], n)
    p7 = 5/36 * winProbability(ThreeRollProbabilities[8], n)
    p8 = 4/36 * winProbability(ThreeRollProbabilities[9], n)
    p9 = 3/36 * winProbability(ThreeRollProbabilities[10], n)
    p10 = 2/36 * winProbability(ThreeRollProbabilities[11], n)
    p11 = 1/36 * winProbability(ThreeRollProbabilities[12], n)
    rollWinProb = p1+p2+p3+p4+p5+p6+p7+p8+p9+p10+p11

    return max(rollWinProb, currentWinProb)

def winProbability(p, n):
    return (1-p) ** n

def thirdRollOrNotWithScore(p, n, score):
    currentWinProb = winProbability(p, n)
    p = []
    p.append(1/36 * winProbability(ThreeRollProbabilities[2], n))
    p.append(2/36 * winProbability(ThreeRollProbabilities[3], n))
    p.append(3/36 * winProbability(ThreeRollProbabilities[4], n))
    p.append(4/36 * winProbability(ThreeRollProbabilities[5], n))
    p.append(5/36 * winProbability(ThreeRollProbabilities[6], n))
    p.append(6/36 * winProbability(ThreeRollProbabilities[7], n))
    p.append(5/36 * winProbability(ThreeRollProbabilities[8], n))
    p.append(4/36 * winProbability(ThreeRollProbabilities[9], n))
    p.append(3/36 * winProbability(ThreeRollProbabilities[10], n))
    p.append(2/36 * winProbability(ThreeRollProbabilities[11], n))
    p.append(1/36 * winProbability(ThreeRollProbabilities[12], n))
    rollWinProb = 0
    for i in range(score-1, 11):
        rollWinProb += p[i]

    print(f"curr: {currentWinProb}   ifRoll: {rollWinProb}")
    return rollWinProb > currentWinProb

for i in range(2, 13):
    percentage = floatToPercent(pFunction1Roll(i))
    percentage =  ' ' + percentage if len(percentage) == 5 else percentage
    #print(f"{' '+str(i) if i<10 else i}: {percentage}")
    OneRollProbabilities[i] = pFunction1Roll(i)
#print(OneRollProbabilities)

for i in range(2, 13):
    percentage = floatToPercent(pFunction2Roll(i))
    percentage =  ' ' + percentage if len(percentage) == 5 else percentage
    #print(f"{' '+str(i) if i<10 else i}: {percentage}")
    TwoRollProbabilities[i] = pFunction2Roll(i)
#print(TwoRollProbabilities)


for i in range(2, 13):
    percentage = floatToPercent(pFunction3Roll(i))
    percentage =  ' ' + percentage if len(percentage) == 5 else percentage
    #print(f"{' '+str(i) if i<10 else i}: {percentage}")
    ThreeRollProbabilities[i] = pFunction3Roll(i)
#print(ThreeRollProbabilities)

for i in range(2, 13):
    print(i, thirdRollOrNotWithScore(ThreeRollProbabilities[i], 10, 10))