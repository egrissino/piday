'''

Calculating Pi
s
Using the Day and the Month, happens every year

DD/MM = pi
MM/DD = pi

'''

from calcpi import PiDay

def getRatio (day, month, year):
    '''
    Calculate Month day ratio in LE form
    '''
    _ = year
    return float(day)/float(month)


def getRatioUs (day, month, year):
    '''
    Calculate Month day ratio in US form
    '''
    _ = year
    return float(month)/float(day)


def getDiff (day, month, year):
    '''
    Get Diff from pi
    '''
    return abs (getRatio (day, month, year) - PiDay.pi)


def getDiffUs (day, month, year):
    '''
    Get Diff from pi in Us form
    '''
    return abs (getRatioUs (day, month, year) - PiDay.pi)


def main ():
    '''
    Approx Pi and calculate Pi Day
    '''
    d, m, y, diff = PiDay.calculatePiDay (getDiff)
    pd = PiDay(d, m, y, getRatio (d, m, y), "{0:02d}/{1:02d} : {3:.5f} : {4:5e}", getDiff)
    print (pd)
    
    d, m, y, diff = PiDay.calculatePiDay (getDiffUs)
    pd = PiDay(d, m, y, getRatioUs (d, m, y), "{1:02d}/{0:02d} : {3:.5f} : {4:5e}", getDiffUs)
    print (pd)

if __name__ == "__main__":
    main ()