import hashlib
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def hash_password(password):
    try:
        # Hash the password using SHA-256
        sha256 = hashlib.sha256()
        sha256.update(password.encode('utf-8'))
        return sha256.hexdigest()
    except Exception as e:
        print(f"Error hashing the password: {e}")
        return None

def save_account_info(username, password_hash, email):
    try:
        # Save the account info to a file
        with open(f"{username}_account.txt", "w") as f:
            f.write(password_hash + "\n" + email)
        print(f"Account for {username} saved successfully.")
    except IOError as e:
        print(f"Error saving account information: {e}")

def validate_password(username, entered_password):
    try:
        file_path = f"{username}_account.txt"
        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                stored_hash = f.readline().strip()
                user_email = f.readline().strip()
            
            # Hash the entered password and compare it
            entered_hash = hash_password(entered_password)
            if entered_hash and entered_hash == stored_hash:
                print("Password validated successfully!")
            else:
                print("Invalid password!")
                send_email_alert(username, user_email)
        else:
            print("No account found for that username!")
    except IOError as e:
        print(f"Error reading account information: {e}")

def send_email_alert(username, recipient_email):
    if recipient_email:
        try:
            # Set up the email parameters
            from_email = "lazypops735@gmail.com"
            password = "sbih csep fmsx skym "
            subject = "Alert: Invalid login attempt"
            body = f"Dear {username},\n\nWe noticed an invalid login attempt on your account. If this wasn't you, please change your password immediately."
            
            # Create the email message
            message = MIMEMultipart()
            message['From'] = from_email
            message['To'] = recipient_email
            message['Subject'] = subject
            message.attach(MIMEText(body, 'plain'))
            
            # Set up the SMTP server and send the email
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(from_email, password)
            server.sendmail(from_email, recipient_email, message.as_string())
            server.quit()
            print(f"Alert email sent to {recipient_email}")
        except Exception as e:
            print(f"Error sending email: {e}")

def main():
    while True:
        print("Password Security Tool")
        print("1. Create a new account")
        print("2. Login")
        choice = input("Choose an option (1/2): ")
        
        if choice == "1":
            username = input("Enter a username: ")
            password = input("Enter your password: ")
            email = input("Enter your email: ")
            
            password_hash = hash_password(password)
            if password_hash:
                save_account_info(username, password_hash, email)
        
        elif choice == "2":
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            
            validate_password(username, password)
        
        else:
            print("Invalid choice. Please choose 1 or 2.")
        
        continue_choice = input("Do you want to continue (y/n)? ")
        if continue_choice.lower() != "y":
            break

if __name__ == "__main__":
    main()
