create an input file sample.log. It has job name and the status
analyzer.py:
Create a method parse_line, record from sample.log is passed as a parameter to this method. This method then strips and splits the record into 2 parts and returns job and status. If the record is blank or does not have a status, then it returns appropriate message.
day26.py:
It imports parse_line from analyzer.py, reads the input file. The read line is passed as a parameter to the method parse_line. All necessary are created throughout the execution. Execute the script as 'python day26.py'.
The output would look as below
INFO:root:started
INFO:root:Reading sample.log
Result: {'job': 'PAYROLL', 'status': 'OK'}
Result: {'job': 'REPORTS', 'status': 'OK'}
Result: {'job': 'BACKUP', 'status': 'ABEND'}
Result: None
Result: {'job': 'RUNSTAT', 'status': 'OK'}
Result: {'job': 'REORG', 'status': 'No status available'}
INFO:root:Read 6 row(s)
INFO:root:finished