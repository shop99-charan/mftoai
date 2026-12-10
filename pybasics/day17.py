# day17.py — transcribed from Charan's work-laptop photo, Dec 10, 2026
# His own code, not new code. Copy to mftoai/pybasics/ on the PC laptop and push from there only.
import datetime
import requests

today = datetime.date.today()
print(today)
future = today + datetime.timedelta(days=30)
past = today + datetime.timedelta(days=-30)
print("Today     :", today.strftime("%Y-%m-%d"))
print("Today1    :", today.strftime("%m-%d-%Y"))
print("In 30 days :", future.strftime("%Y-%m-%d"))
print("In -30 days:", past.strftime("%Y-%m-%d"))
print("Requests version:", requests.__version__)
