class ElectricityBill:
    def __init__(self):
        self.units_consumed = float(input("Enter units consumed: "))
        self.cost_per_unit = float(input("Enter cost per unit: "))

    def calculate_bill(self):
        total = self.units_consumed * self.cost_per_unit
        print("Total Electricity Bill =", total)

e = ElectricityBill()
e.calculate_bill()