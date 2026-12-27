
def get_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount < 0:
                print("Amount cannot be negative!")
            else:
                return amount
        except ValueError:
            print("Please enter a valid number.")


print("===== RENT CALCULATOR =====")

try:
    members = int(input("Enter number of flatmates: "))

    if members <= 0:
        print("Number of flatmates must be greater than zero.")

    else:
        rent = get_amount("Enter monthly rent: ")
        electricity = get_amount("Enter electricity bill: ")
        water = get_amount("Enter water bill: ")
        internet = get_amount("Enter internet bill: ")
        other = get_amount("Enter other expenses: ")

        total = rent + electricity + water + internet + other

        share = total / members

        print("\n===== EXPENSE SUMMARY =====")
        print("House Rent: Rs.", rent)
        print("Electricity: Rs.", electricity)
        print("Water: Rs.", water)
        print("Internet: Rs.", internet)
        print("Other Expenses: Rs.", other)

        print("--------------------------")
        print("Total Expenses: Rs.", round(total, 2))
        print("Number of Flatmates:", members)
        print("Each Person Pays: Rs.", round(share, 2))

except ValueError:
    print("Please enter a valid number of flatmates.")

