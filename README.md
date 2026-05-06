# Product Plan Mail Automation

An automated Python-based email system to send Product Plan updates professionally through email.
This project helps automate the process of sharing development plans, sprint updates, release communications, and planned enhancements with internal teams or clients.

---

## Features

* Automated email sending using Python
* Professional HTML/Text email formatting
* SMTP integration
* Support for multiple recipients
* Easy configuration setup
* Clean and simple project structure
* Ready for GitHub deployment

---

## Project Structure

```bash
product_plan_mail_automation/
│
├── main.py
├── config.py
├── requirements.txt
├── service_account.json
├── README.md
└── templates/
    └── mail_template.html
```

---

## Technologies Used

* Python 3
* SMTP
* EmailMessage
* SSL
* Git & GitHub

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Shubh9117/product_plan_mail_automation.git
```

### 2. Navigate to Project Folder

```bash
cd product_plan_mail_automation
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

---

## Configuration

Update the required credentials inside your configuration file.

Example:

```python
EMAIL = "your_email@gmail.com"
PASSWORD = "your_app_password"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
```

---

## Running the Project

```bash
python main.py
```

---

## Common Errors & Solutions

### 1. `service_account.json not found`

Make sure the `service_account.json` file is placed in the project root directory.

---

### 2. SMTP Authentication Error

* Enable 2-Step Verification in Gmail
* Generate an App Password
* Use App Password instead of your normal Gmail password

---

## Future Enhancements

* GUI Interface
* Excel-based recipient upload
* Scheduled email automation
* Attachment support
* AI-generated email content
* Dashboard for tracking mail status

---

## Author

Shubham Shende
Product Testing | AI & Automation Enthusiast

---

## License
This project is for educational and internal automation purposes.
