import gspread

class GoogleSheetsClient:
    def __init__(self):
        # Authenticates via the OAuth credentials in your root directory
        self.gc = gspread.oauth(
            credentials_filename='credentials.json',
            authorized_user_filename='sheets_token.json'
        )
        # Open your tracker spreadsheet
        self.sheet = self.gc.open("Outreach Tracker").sheet1

    def get_unprocessed_rows(self):
        all_records = self.sheet.get_all_records()
        pending = []
        
        # Track 1-based indexing for Google Sheets rows (row 1 is headers)
        for idx, row in enumerate(all_records, start=2):
            if not row.get("Status") or row["Status"].strip() == "":
                pending.append((idx, row))
        return pending

    def update_status(self, row_index, status_text):
        # Assumes 'Status' is Column D (Column 4)
        self.sheet.update_cell(row_index, 4, status_text)