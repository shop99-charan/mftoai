import argparse
import csv
import logging

logging.basicConfig(level=logging.INFO)
logging.info("started")

parser = argparse.ArgumentParser()
parser.add_argument("--file", required=True)
args = parser.parse_args()

logging.info("Reading %s", args.file)
with open(args.file) as f:
    rows = list(csv.DictReader(f))
logging.info("Read %d rows", len(rows))
for row in rows:
    if int(row["balance"]) < 1000:
        print(row)
logging.info("finished")
