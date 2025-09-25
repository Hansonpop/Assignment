def get_days(h, m, s):
    total_seconds = h * 3600 + m * 60 + s
    return total_seconds / 86400

def convert_to_days():
    h = int(input('Input hours:'))
    m = int(input('Input minutes: '))
    s = int(input('Input seconds: '))
    jk = get_days(h,m,s)
    print("The number of days is: ", jk)


convert_to_days()