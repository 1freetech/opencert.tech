import csv, io
sample = 'Subcategory,Inclusion Setting\nLogon,Success and Failure\nProcess Creation,Success\nLogoff,No Auditing\n'
rows = {r['Subcategory']: r['Inclusion Setting'] for r in csv.DictReader(io.StringIO(sample))}
assert rows['Logon'] == 'Success and Failure'
assert rows['Process Creation'] == 'Success'
assert rows['Logoff'] == 'No Auditing'
assert rows.get('Other Logon/Logoff Events') is None
