def format_date(date_str):
    month, day, year = date_str.split("/")  # MM/DD/YYYY

    return year + day + month               # YYYYDDMM
