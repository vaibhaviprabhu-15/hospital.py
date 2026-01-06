import sys

# Usage:
# python patient_health.py <name> <ward> <diagnosis> <score1> <score2> <score3>

if len(sys.argv) != 7:
    print("Usage: python patient_health.py <name> <ward> <diagnosis> <score1> <score2> <score3>")
    sys.exit(1)

# Reading command-line arguments
name = sys.argv[1]
ward = sys.argv[2]
diagnosis = sys.argv[3]

try:
    score1 = float(sys.argv[4])
    score2 = float(sys.argv[5])
    score3 = float(sys.argv[6])
except ValueError:
    print("Health parameter scores must be numeric.")
    sys.exit(1)

# Calculate average score
average = (score1 + score2 + score3) / 3

# Determine health status
if 90 <= average <= 100:
    status = "Critical Care Not Required"
elif 80 <= average < 90:
    status = "Stable"
elif 65 <= average < 80:
    status = "Under Observation"
elif 50 <= average < 65:
    status = "Needs Attention"
elif 40 <= average < 50:
    status = "High Risk"
else:
    status = "Critical"

# Display result
print("\n--- Patient Health Report ---")
print(f"Patient Name   : {name}")
print(f"Ward           : {ward}")
print(f"Diagnosis Type : {diagnosis}")
print(f"Average Score  : {average:.2f}")
print(f"Health Status  : {status}")
