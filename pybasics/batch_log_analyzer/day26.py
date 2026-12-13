import logging
from analyzer import parse_line

logging.basicConfig(level=logging.INFO)
logging.info("started")

row_count = 0
file_name = "sample.log"
logging.info("Reading %s", file_name)
with open(file_name) as f:
    for row in f:
        row_count = row_count + 1
        result = parse_line(row)
        print("Result:",result)
logging.info("Read %d row(s)", row_count)
logging.info("finished")