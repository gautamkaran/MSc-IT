# Hypothesis Testing on Sales Data

def calculate_average(data):
    return sum(data) / len(data)

def display_data(title, data):
    print("\n", title)
    print("-" * 35)
    for i in range(len(data)):
        print("Month", i + 1, ":", data[i])

before_sales = [120, 130, 125, 140, 135, 128]
after_sales = [150, 160, 155, 170, 165, 158]

print("=" * 50)
print(" HYPOTHESIS TESTING ON SALES DATA")
print("=" * 50)

display_data("Sales Before Marketing Campaign", before_sales)
display_data("Sales After Marketing Campaign", after_sales)

before_average = calculate_average(before_sales)
after_average = calculate_average(after_sales)
difference = after_average - before_average

print("\n" + "=" * 50)
print("AVERAGE SALES")
print("=" * 50)
print("Average Sales Before Campaign :", round(before_average, 2))
print("Average Sales After Campaign :", round(after_average, 2))
print("Difference in Average Sales :", round(difference, 2))

print("\n" + "=" * 50)
print("HYPOTHESES")
print("=" * 50)
print("H0 : Marketing campaign did NOT increase average sales.")
print("H1 : Marketing campaign increased average sales.")
print("\nType of Test : One-Tailed Test")

print("\n" + "=" * 50)
print("HYPOTHESIS RESULT")
print("=" * 50)

if after_average > before_average:
    print("Average sales after campaign are higher.")
    print("H1 is supported.")
    print("The marketing campaign appears to have increased sales.")
elif after_average < before_average:
    print("Average sales after campaign are lower.")
    print("H0 is supported.")
    print("The marketing campaign did not increase sales.")
else:
    print("Both averages are equal.")
    print("H0 is supported.")
    print("No increase in average sales is observed.")

if before_average != 0:
    percentage_change = difference / before_average * 100
    print("\nPercentage Change :", round(percentage_change, 2), "%")

print("\n" + "=" * 50)
print("FINAL CONCLUSION")
print("=" * 50)

if after_average > before_average:
    print("Sales increased after the marketing campaign.")
    print("Therefore, based on the observed averages,")
    print("the Alternative Hypothesis (H1) is supported.")
else:
    print("Sales did not increase after the marketing campaign.")
    print("Therefore, the Null Hypothesis (H0) is supported.")

print("=" * 50)