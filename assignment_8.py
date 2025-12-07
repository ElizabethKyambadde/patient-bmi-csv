import csv

# open the input file
try:
    infile = open("patient_data.csv", "r")
except FileNotFoundError:
    print("File not found. Please make sure patient_data.csv is there.")
    exit()

reader = csv.reader(infile)
header = next(reader)  # skip header

# open the output file
outfile = open("processed_patient_data.csv", "w", newline="")
writer = csv.writer(outfile)

# write new header
writer.writerow(header + ["BMI"])

for row in reader:
    patient_id = row[0]
    name = row[1]
    age = row[2]
    height = row[3]
    weight = row[4]

    try:
        h = float(height)
        w = float(weight)
        if h == 0:
            bmi = "Error"
        else:
            bmi = round(w / (h * h), 2)
    except:
        bmi = "Error"

    writer.writerow([patient_id, name, age, height, weight, bmi])

infile.close()
outfile.close()

print("Done. Check processed_patient_data.csv")
