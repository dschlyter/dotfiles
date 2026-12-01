#!/usr/bin/env python3
import json
import urllib.request
from datetime import datetime, timedelta

# Calculate date range
end_date = datetime.now().date()
start_date = end_date - timedelta(days=395)

# Fetch data from Riksbank API
url = f"https://api.riksbank.se/swea/v1/Observations/SEKUSDPMI/{start_date}/{end_date}"
response = urllib.request.urlopen(url)
data = {entry['date']: entry['value'] for entry in json.loads(response.read())}

# Get rates for 1st of each month (or previous available date)
#
# NOTE for tax (K4/omkostnadsbelopp): Skatteverket says to convert at the rate on the
# acquisition/disposal date. There's no explicit weekend/holiday rule for shares, but
# the analogous rule elsewhere (lag 2000:46) uses the closest *preceding* bank day,
# i.e. the rate in force at the time.
# https://www.faronline.se/dokument/skatteverket/rattsfallssamling/2007/skvrs20070014/
# https://www.faronline.se/dokument/skatteverket/stallningstaganden2/2021/skvstallningst2021053101/
print("Target Date\tRate\tActual Date")

today = datetime.now()
for i in range(12, -1, -1):
    # Calculate 1st of month going back i months
    year = today.year
    month = today.month - i
    while month < 1:
        month += 12
        year -= 1
    target = f"{year:04d}-{month:02d}-01"

    actual = max([d for d in data.keys() if d <= target], default=None)
    if actual:
        print(f"{target}\t{data[actual]}\t{actual}")
