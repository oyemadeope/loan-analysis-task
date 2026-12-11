import numpy as np

file_path = "Loan_prediction_dataset.csv"

# Open the CSV file and read its contents into a variable
csv_file = open(file_path, "r")
file_contents = csv_file.readlines()
csv_file.close()

# Load the LoanAmount column (index 8) as a NumPy array
loan_amounts = np.genfromtxt(
    file_contents,
    delimiter=",",
    skip_header=1,
    usecols=(8,),
    dtype=float,
)

# Remove missing values (empty LoanAmount cells become NaN)
loan_amounts = loan_amounts[~np.isnan(loan_amounts)]

mean_loan = np.mean(loan_amounts)
median_loan = np.median(loan_amounts)
std_loan = np.std(loan_amounts)

print(f"Number of loan amounts: {loan_amounts.size}")
print(f"Mean loan amount:   {mean_loan:.2f}")
print(f"Median loan amount: {median_loan:.2f}")
print(f"Standard deviation: {std_loan:.2f}")
