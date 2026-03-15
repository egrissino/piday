'''

Caluate Pi Day

'''

class PiDay:
    pi = 3.141592653589793
    days = range(1,32)
    months = range(1,13)    # 1 - 12
    years = range(1,10000)  # 1 - 9999
    longM = [1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1]

    def __init__(self, d, m, y, approx, format, func):
        '''
        Initialize Pi Day class
        '''
        self.d = d
        self.m = m
        self.y = y
        self.pi = approx
        self.fmt = format
        self.diffFunc = func

    def __repr__ (self):
        '''
        Textual representation
        '''
        return self.fmt.format(self.d, self.m, self.y, self.pi, self.diffFunc (self.d, self.m, self.y))

    def calculatePiDay (diffFunc):
        '''
        Loop over all days in the year to find Pi Day
        '''
        pi_d = 1
        pi_m = 1
        pi_y = 1
        min_diff = diffFunc(pi_d, pi_m, pi_y)

        for y in PiDay.years:
            for m in PiDay.months:
                for d in PiDay.days:
                    if (d == 31) and not PiDay.longM[m-1]:
                        continue
                    if (m == 2) and (d > 28):
                        # every year is leap year
                        if (d > 29):
                            continue
                    
                    diff = diffFunc(d, m, y)
                    if (diff < min_diff):
                        pi_d = d
                        pi_m = m
                        pi_y = y
                        min_diff = diff
        
        return pi_d, pi_m, pi_y, min_diff