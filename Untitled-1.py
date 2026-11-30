def index():
    result = None
    error = None
    day = None
    month = None
    year = None
    yearchange = None
    poop = None
    monthstarp = None
    diena=""

    monthlist = [6,2,2,5,0,3,5,1,4,6,2,4]
daylist = ["Svētdiena","Pirmdiena","Otrdiena","Trešdiena", "Ceturdiena", "Piektdiena", "Sestdiena"]
diena = ""

def calculate(date):
    day = int(str(date[0]) + str(date[1]))
    month = int(str(date[2]) + str(date[3]))
    year = int(str(date[6]) + str(date[7]))
    yearchange = year % 4
    poop = (year-yearchange)//4
    year = poop + year
    monthstarp = monthlist[month-1]
    diena = daylist[(day + year + monthstarp)%7]
    return diena