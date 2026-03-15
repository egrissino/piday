'''

Calculating Pi

Using the Month and the year

MM/YYYY = pi
YYYY/MM = pi

'''

from calcpi import PiDay

def getRatio (day, month, year):
    '''
    Calculate month year ratio
    '''
    _ = day
    return float(month)/float(year)


def getDiff (day, month, year):
    '''
    Get Diff from pi
    '''
    return abs (getRatio (day, month, year) - PiDay.pi)


def getRatioRev (day, month, year):
    '''
    Calculate month year ratio
    '''
    _ = day
    return float(year)/float(month)


def getDiffRev (day, month, year):
    '''
    Get Diff from pi
    '''
    return abs (getRatioRev (day, month, year) - PiDay.pi)


def main ():
    '''
    find pi Month and pi approx 
    '''
    d, m, y, diff = PiDay.calculatePiDay (getDiff)
    pd = PiDay(d, m, y, getRatio (d, m, y), "{1:02d}/{2:04d} : {3:.5f} : {4:e}", getDiff)
    print (pd)

    dr, mr, yr, diffr = PiDay.calculatePiDay (getDiffRev)
    pdr = PiDay(dr, mr, yr, getRatioRev (dr, mr, yr), "{2:04d}/{1:02d} : {3:.5f} : {4:e}", getDiffRev)
    print (pdr)
    

if __name__ == "__main__":
    main ()

       