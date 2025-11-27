# Use this file to write your code
import csv
import json
import sys

input_file = '/home/labadmin/PycharmProjects/pythonProject/CSV File/iris.csv'
output_file = '/home/labadmin/PycharmProjects/pythonProject/CSV File/iris-summary.json'
data = []

try:
    with open(input_file, 'r') as file:
        csv_data = csv.DictReader(file)

        for rec in csv_data:
            data.append(rec)

except IOError:
    print('Failed to read file')

if not data:
    raise ValueError('No data found')

print('type of data: {}'.format(type(data)))
species = set()
counts = {}

for s in data:
    species.add(s['species'])
    if s['species'] in counts:
        counts[s['species']] += 1
    else:
        counts[s['species']] = 1

result = {
    'species': list(species),
    'counts': counts
}

print(result)

try:
    with open(output_file, 'w') as f:
        json.dump(result, f, indent=2)
except IOError:
    print('failed to write to json file')
except:
    print(sys.exc_info())
