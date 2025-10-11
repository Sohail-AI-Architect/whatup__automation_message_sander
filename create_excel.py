import pandas as pd

# ✅ WhatsApp message data (you can increase contacts later)
data = {
    "Name": ["Ali Khan", "Sara Ahmed"],
    "Phone": ["923343586725", "923403454740"],
    "Message": [
        "Hello Ali! 👋 This is a test message from automated WhatsApp bot.",
        "Hi Sara! 😊 Hope you're doing well. This is an automated test message."
    ]
}

# ✅ Create DataFrame
df = pd.DataFrame(data)

# ✅ Save to Excel file
excel_path = "contacts.xlsx"
df.to_excel(excel_path, index=False)

print(f"✅ Excel file created successfully: {excel_path}")
