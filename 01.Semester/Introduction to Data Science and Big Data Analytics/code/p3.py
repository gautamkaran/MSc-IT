# Aim: To compare the average sales before and after a marketing campaign and check whether the marketing campaign increased sales.

# Hypothesis Testing on Sales Data

# 1. Sales Data
before_sales = [120, 130, 125, 140, 135, 128]
after_sales = [150, 160, 155, 170, 165, 158]

# 2. Display Sales
for title, data in [("Sales Before Marketing Campaign", before_sales),
                    ("Sales After Marketing Campaign", after_sales)]:
    print("\n", title)
    for i, value in enumerate(data):
        print("Month", i + 1, ":", value)

# 3. Calculate Average
before_avg = sum(before_sales) / len(before_sales)
after_avg = sum(after_sales) / len(after_sales)
difference = after_avg - before_avg

print("\nAVERAGE SALES")
print("Average Sales Before Campaign :", round(before_avg, 2))
print("Average Sales After Campaign :", round(after_avg, 2))
print("Difference in Average Sales :", round(difference, 2))

# 4. Hypotheses
print("\nHYPOTHESES")
print("H0 : Marketing campaign did NOT increase average sales.")
print("H1 : Marketing campaign increased average sales.")
print("Type of Test : One-Tailed Test")

# 5. Hypothesis Result
print("\nHYPOTHESIS RESULT")

if difference > 0:
    print("Average sales after campaign are higher.")
    print("H1 is supported.")
    print("The marketing campaign appears to have increased sales.")
elif difference < 0:
    print("Average sales after campaign are lower.")
    print("H0 is supported.")
    print("The marketing campaign did not increase sales.")
else:
    print("Both averages are equal.")
    print("H0 is supported.")
    print("No increase in average sales is observed.")

# 6. Percentage Change
if before_avg != 0:
    percentage = difference / before_avg * 100
    print("\nPercentage Change :", round(percentage, 2), "%")

# 7. Final Conclusion
print("\nFINAL CONCLUSION")

if difference > 0:
    print("Sales increased after the marketing campaign.")
    print("Therefore, based on the observed averages,")
    print("the Alternative Hypothesis (H1) is supported.")
else:
    print("Sales did not increase after the marketing campaign.")
    print("Therefore, the Null Hypothesis (H0) is supported.")
