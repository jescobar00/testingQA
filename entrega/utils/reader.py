import csv
import json
class Reader:
    @staticmethod
    def readUsersCSV():
        with open("data/users.csv", newline="") as file:
            dr = csv.DictReader(file)
            return list(dr)

    @staticmethod
    def readProductsJSON():
        with open("data/products.json") as file:
            return json.load(file)
