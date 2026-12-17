import pandas as pd

# This is a Python script to compare building .CSV file and internal .CSV file to identify keycard descrepancies
# Step 1: Load files into memory and print a preview to make sure tables (DataFrames) look correct

building_df = pd.read_csv("building_df.csv", dtype=str)
internal_df = pd.read_csv("internal_df.csv", dtype=str)

# print("----- BUILDING DATA: -----")
# print(building_df)

# print("\n----- INTERNAL DATA: -----")
# print(internal_df)

# Step 2: Clean and Standardize the data
# Create clean helper columns for accurate matching without ruining original names
# strip is removing any extra spaces in cells, and lower is lowercasing everything for an easier match

building_df["clean_card"] = building_df["card_number"].str.strip()
internal_df["clean_card"] = internal_df["card_number"].str.strip()

building_df["clean_name"] = building_df["employee_name"].str.strip().str.lower()
internal_df["clean_name"] = internal_df["employee_name"].str.strip().str.lower()

# print("\n----- CLEANED BUILDING DATA: -----")
# print(building_df)

# Step 2A: Check for duplicate assignments to the same card!
# set value keep=False flags ALL occurrences of a duplicate card, not just the second one/ assignment
building_dupes = building_df[building_df["clean_card"].duplicated(keep=False) & building_df["clean_card"].notna()]
internal_dupes = internal_df[internal_df["clean_card"].duplicated(keep=False) & internal_df["clean_card"].notna()]

if not building_dupes.empty:
    print("\n⚠️ WARNING: Duplicate card numbers found in Building PDF:")
    print(building_dupes[["card_number", "employee_name"]].to_string(index=False))
if not internal_dupes.empty:
    print("\n⚠️ WARNING: Duplicate card numbers found in Internal PDF:")
    print(internal_dupes[["card_number", "employee_name"]].to_string(index=False))


# Step 3: Merge the tables (aka DataFrames in pandas) to compare information
merged_df = pd.merge(
    building_df,
    internal_df,
    on="clean_card",
    how="outer",
    suffixes=("_building", "_internal")
)

# print("\n----- MERGED TABLE -----")
# print(merged_df)

# Step 4: Identify and Label the discrepancies
def check_discrepancy(row):
    # Check if the card number is missing completely from one of the files
    if pd.isna(row["card_number_building"]):
        return "Missing from Building Report"
    elif pd.isna(row["card_number_internal"]):
        return "Missing from Internal Report"
    
    # Check if the card exists in both, but one has no name assigned
    elif pd.isna(row["clean_name_building"]):
        return "Unassigned in Building Report"
    elif pd.isna(row["clean_name_internal"]):
        return "Unassigned in Internal Report"
    
    # Check if there is a name mismatch assigned to same card
    elif row["clean_name_building"] != row["clean_name_internal"]:
        return "Name Mismatch"
    
    # If none of the above triggered, everything matches!
    else:
        return "---"

merged_df["issue_type"] = merged_df.apply(check_discrepancy, axis=1)
print("\n ----- LABELED RESULTS -----")
print(merged_df[["clean_card", "employee_name_building", "employee_name_internal", "issue_type"]])

# Return the short list of issues to report back to the Fcailities team for investigation
short_list_df = merged_df[merged_df["issue_type"] != "---"]
columns_for_team = [
    "clean_card", 
    "employee_name_building", 
    "employee_name_internal", 
    "issue_type"
]

final_report = short_list_df[columns_for_team]
final_report =final_report.rename(columns={
    "clean_card" : "Key Card ID",
    "employee_name_building" : "Building System Name",
    "employee_name_internal" : "Internal System Name",
    "issue_type" : "Issue Type"
})

print("-------------------------")
print("----- FINAL RESULTS -----")
print(f"Audit complete! {len(final_report)} discrepancies found\n")
print(final_report.to_string(index=False))

# Export report to .CSV file
final_report.to_csv("key_card_discrepancies_for_team.csv", index=False)
print("----- FINAL RESULTS -----")
print(f"Audit complete! {len(final_report)} discrepancies found.")
print("\nSaved clean short list to key_card_discrepancies_for_team.csv!")