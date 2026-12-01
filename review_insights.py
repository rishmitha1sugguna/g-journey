import csv

with open("reviews.csv") as f:
    
    reader = csv.DictReader(f)
    for row in reader:
        print(type(row["rating"]))
    
        break
        

        