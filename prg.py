def return_month_days(month):
    if month in ['april','june','sept','nov']:
        return 30
    elif month in ['jun','mar','july','aug','oct','dec']:
        return 31
    else:
        return 28
print(return_month_days('june'.lower()))

