# Project Title
====================================================================
KEYCARD AUDIT TOOL - USER GUIDE (MAC)
====================================================================

WHAT THIS DOES:
This tool compares the Building keycard list against our Internal keycard list. It automatically checks for duplicate card assignments, missing cards, blank names, and name mismatches, then creates a clean report for the Team to review discrepancies.

--------------------------------------------------------------------
STEP 1: DOWNLOAD THE PROJECT FOLDER TO YOUR DESKTOP
--------------------------------------------------------------------
1. Open the shared "keycard_audit" folder in Google Drive.
2. Download the entire folder to your computer. (Google Drive will save it as a .zip file in your Downloads folder).
3. Go to your Downloads folder and double-click the .zip file to unzip it into a regular folder named "keycard_audit".
4. Drag and drop the unzipped "keycard_audit" folder onto your Desktop.

--------------------------------------------------------------------
STEP 2: PREPARE YOUR DATA FILES
--------------------------------------------------------------------
Before running the tool, export your two updated Google Sheets as CSV files (File > Download > Comma Separated Values (.csv)).

1. Name the building file exactly: building_df.csv
2. Name the internal file exactly: internal_df.csv

IMPORTANT FORMATTING RULES FOR BOTH FILES:
* Column A (first column) header must be named: card_number
* Column B (second column) header must be named: employee_name
* Do not include any extra columns or row numbers; just those two columns.

Move both CSV files into your "keycard_audit" folder on your Desktop, replacing the old ones.

--------------------------------------------------------------------
STEP 3: OPEN TERMINAL ON YOUR MAC
--------------------------------------------------------------------
1. Press Command + Spacebar on your keyboard to open Spotlight Search.
2. Type "Terminal" and press Return (Enter). A text window will open.
3. Copy and paste this exact command to jump to your Desktop folder, then press Return (Enter):

cd ~/Desktop/keycard_audit

--------------------------------------------------------------------
STEP 4: SET UP & RUN THE SCRIPT
--------------------------------------------------------------------
Copy and paste the following commands into Terminal one at a time, pressing Return (Enter) after each one.

--- FIRST-TIME SETUP ONLY (Skip to "EVERY TIME YOU RUN IT" if already done) ---

1. Create your virtual environment:
python3 -m venv venv

2. Activate the environment:
source venv/bin/activate

3. Install the required data tool (pandas):
pip install -r requirements.txt

--- EVERY TIME YOU RUN IT AFTERWARDS ---

1. Make sure your environment is active (you should see "(venv)" next to your name in Terminal. If not, run this):
source venv/bin/activate

2. Run the audit script:
python3 audit.py

--------------------------------------------------------------------
STEP 5: VIEW YOUR RESULTS
--------------------------------------------------------------------
Once Terminal says "Audit complete!", look inside this main project folder. You will see a newly generated file called:

key_card_discrepancies_for_team.csv

You can double-click this file to open it in Excel/Numbers, or upload it back to Google Drive to share with the team.
Import location: Replace Spreadsheet
Separator type: Detect automatically
UNCHECK the "Convert text to numbers, dates, and formulas" box

====================================================================
OPTIONAL: EDITING THE CODE
====================================================================
You do not need special software to run this tool. However, if you ever want to view or edit the Python code inside audit.py, we recommend downloading Visual Studio Code (VS Code) for free here:
https://visualstudio.com
