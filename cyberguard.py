print("========================================")
print("           CYBERGUARD v1.0")
print("     PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()
print("Welcome, Security Analyst!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()

username = str(input("Enter username: "))
email_address = str(input("Enter email address: "))
password = str(input("Enter password for " + username + ": "))
age = int(input("Enter age: "))
ip_address = str(input("Enter IP address: "))
failed_login_attempts = int(input("Enter failed login attempts: "))
account_status_input = str(input("Is the account Active or Inactive? ")).lower()

if account_status_input == "active":
    account_active = True
    account_status = "ACTIVE"
else:
    account_active = False
    account_status = "INACTIVE"

if len(password) < 8:
    password_assessment = "WEAK"
elif len(password) < 12:
    password_assessment = "MODERATE"
else:
    password_assessment = "STRONG"

login_risk_score = float(failed_login_attempts)

if login_risk_score == 0.0:
    login_alert = "No failed login attempts detected."
elif login_risk_score < 5.0:
    login_alert = "Low security alert: failed login attempts detected."
else:
    login_alert = "Critical warning: Possible brute-force attack."

if account_active == False:
    account_alert = "Account access is currently disabled."
elif failed_login_attempts < 5:
    account_alert = "No critical login threat detected."
else:
    account_alert = "Account is active with a critical login threat."

if failed_login_attempts >= 5:
    threat_level = "HIGH"
    recommendation = "Investigate the login activity and secure"
    recommendation_continued = "the account immediately."
elif failed_login_attempts >= 1 or account_active == False:
    threat_level = "MODERATE"
    recommendation = "Review the login activity and confirm"
    recommendation_continued = "the account status with its owner."
else:
    threat_level = "LOW"
    recommendation = "Continue monitoring the account."
    recommendation_continued = ""

if type(age) == int:
    age_display = str(age)
else:
    age_display = "Unknown"

print()
print("========================================")
print("          CYBERGUARD SECURITY REPORT")
print("========================================")
print()
print("USER INFORMATION")
print("----------------------------------------")
print("Username: " + username)
print("Email: " + email_address)
print("Age: " + age_display)
print("IP Address: " + ip_address)
print("Account Status: " + account_status)
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment: " + password_assessment)
print("Failed Login Attempts: " + str(failed_login_attempts))
print()
print("THREAT DETECTION")
print("----------------------------------------")
print(login_alert)
print(account_alert)
if failed_login_attempts >= 5:
    print("[WARNING] Possible brute-force attack detected.")
print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")
print("THREAT LEVEL: " + threat_level)
print()
print("RECOMMENDATION:")
print(recommendation)
if recommendation_continued != "":
    print(recommendation_continued)
print()
print("========================================")
print("          END OF SECURITY REPORT")
print("========================================")
