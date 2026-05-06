import io
import pandas as pd
import smtplib
import logging
import gspread

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

from config import EMAIL, PASSWORD, SMTP_SERVER, SMTP_PORT
from email_template import SUBJECT, BODY


def send_product_plan_mails(log_callback=None):

    try:

        # =====================================================
        # GOOGLE AUTHENTICATION
        # =====================================================

        SCOPES = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]

        creds = Credentials.from_service_account_file(
            "service_account.json",
            scopes=SCOPES
        )

        # =====================================================
        # GOOGLE SHEET CONNECTION
        # =====================================================

        client = gspread.authorize(creds)

        sheet = client.open(
            "Product_Plan_Emails"
        ).sheet1

        data = sheet.get_all_records()

        df = pd.DataFrame(data)

        if log_callback:
            log_callback(
                "Google Sheet Connected Successfully"
            )

        # =====================================================
        # GOOGLE DRIVE CONNECTION
        # =====================================================

        drive_service = build(
            "drive",
            "v3",
            credentials=creds
        )

        FOLDER_ID = "1b-2eZfGXL9wEtDbUTXLxmqJg-fdJQuNe"

        results = drive_service.files().list(
            q=f"'{FOLDER_ID}' in parents and mimeType='application/pdf'",
            orderBy="createdTime desc",
            pageSize=1,
            fields="files(id, name)"
        ).execute()

        files = results.get("files", [])

        if not files:

            if log_callback:
                log_callback(
                    "No PDF found in Google Drive folder"
                )

            return

        latest_file = files[0]

        file_id = latest_file["id"]

        file_name = latest_file["name"]

        if log_callback:
            log_callback(
                f"Latest PDF Found: {file_name}"
            )

        # =====================================================
        # DOWNLOAD PDF
        # =====================================================

        request = drive_service.files().get_media(
            fileId=file_id
        )

        file_stream = io.BytesIO()

        downloader = MediaIoBaseDownload(
            file_stream,
            request
        )

        done = False

        while not done:
            status, done = downloader.next_chunk()

        file_stream.seek(0)

        if log_callback:
            log_callback(
                "PDF Downloaded Successfully"
            )

        # =====================================================
        # LOGGING
        # =====================================================

        logging.basicConfig(
            filename="email_logs.txt",
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )

        # =====================================================
        # SMTP LOGIN
        # =====================================================

        server = smtplib.SMTP(
            SMTP_SERVER,
            SMTP_PORT
        )

        server.starttls()

        server.login(
            EMAIL,
            PASSWORD
        )

        if log_callback:
            log_callback(
                "Gmail Login Successful"
            )

        # =====================================================
        # SEND EMAILS
        # =====================================================

        for index, row in df.iterrows():

            receiver_name = row["Name"]

            receiver_email = row["Email"]

            try:

                msg = MIMEMultipart()

                msg["From"] = EMAIL

                msg["To"] = receiver_email

                msg["Subject"] = SUBJECT

                body = f'''
Hi {receiver_name},

{BODY}
'''

                msg.attach(
                    MIMEText(body, "plain")
                )

                # ==========================================
                # ATTACH PDF
                # ==========================================

                part = MIMEBase(
                    "application",
                    "octet-stream"
                )

                part.set_payload(
                    file_stream.read()
                )

                encoders.encode_base64(part)

                part.add_header(
                    "Content-Disposition",
                    f"attachment; filename={file_name}"
                )

                msg.attach(part)

                # ==========================================
                # SEND EMAIL
                # ==========================================

                server.sendmail(
                    EMAIL,
                    receiver_email,
                    msg.as_string()
                )

                file_stream.seek(0)

                if log_callback:
                    log_callback(
                        f"Mail Sent -> {receiver_email}"
                    )

                logging.info(
                    f"SUCCESS -> {receiver_email}"
                )

            except Exception as e:

                if log_callback:
                    log_callback(
                        f"Failed -> {receiver_email}"
                    )

                logging.error(
                    f"FAILED -> {receiver_email} -> {str(e)}"
                )

        server.quit()

        if log_callback:
            log_callback(
                "All Emails Sent Successfully"
            )

    except Exception as main_error:

        if log_callback:
            log_callback(str(main_error))