import time
from core.agent import GoogleResearchAgent
from core.drafter import EmailDrafter
from integrations.sheets_client import GoogleSheetsClient
from integrations.gmail_client import GmailClient

def main():
    print("Initializing Outreach Engine Components...")
    sheets = GoogleSheetsClient()
    gmail = GmailClient()
    researcher = GoogleResearchAgent()
    drafter = EmailDrafter()

    targets = sheets.get_unprocessed_rows()
    print(f"Acquired {len(targets)} profiles waiting for processing.\n")

    for row_idx, target in targets:
        name = target.get("Name")
        company = target.get("Company")
        email = target.get("Email")
        
        if not name or not company:
            print(f"Skipping row {row_idx}: Missing crucial data.")
            continue

        print(f"Running Google Context Search: {name} @ {company}")
        sheets.update_status(row_idx, "Researching...")
        
        try:
            # 1. Scrape specific search footprints
            context = researcher.get_context(name, company)
            
            # 2. Write personalized email via Gemini
            email_body = drafter.write_email(name, company, context)
            
            # 3. Create real Gmail Draft
            subject = f"Question regarding {company}'s automation architecture"
            gmail.create_draft(to_email=email, subject=subject, body_text=email_body)
            
            print(f"Success: Draft staged for {name}.")
            sheets.update_status(row_idx, "Draft Staged")
            
            # Respect search limits and API quotas with a minor delay
            time.sleep(2)
            
        except Exception as error:
            print(f"Execution fault encountered at row {row_idx}: {error}")
            sheets.update_status(row_idx, f"Fault: {str(error)[:20]}")

if __name__ == "__main__":
    main()