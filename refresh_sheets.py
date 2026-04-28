import os
import google.auth
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SHEET_ID = os.environ['SHEET_ID']

credentials, _ = google.auth.default(scopes=[
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/bigquery',
])
credentials.refresh(Request())

sheets = build('sheets', 'v4', credentials=credentials)
response = sheets.spreadsheets().batchUpdate(
    spreadsheetId=SHEET_ID,
    body={'requests': [{'refreshDataSource': {'isAll': True}}]},
).execute()

print("Refresh disparado com sucesso.")
