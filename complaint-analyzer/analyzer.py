"""Customer Complaint Analyzer: sorts complaints into categories and counts them."""
import pandas as pd
import re
# Words that point to each category. You can add your own.
KEYWORDS = {
    "Billing": ["charged", "refund", "bill", "payment", "invoice", "recharge"],
    "Network": ["internet", "connection", "signal", "wifi", "network"],
    "Delivery": ["order", "parcel", "item", "package", "delivery"],
    "Login": ["log in", "password", "otp", "locked", "logs me out"],
}


def find_category(complaint):
    """Return the first category whose words appear in the complaint."""
    text = complaint.lower()
    for category, words in KEYWORDS.items():
        for word in words:
            if re.search(r"\b" + word + r"s?\b", text):
                return category
    return "Other"


# 1. Read the data
data = pd.read_csv("complaints.csv")

# 2. Give every complaint a category
data["category"] = data["complaint"].apply(find_category)

# 3. Count complaints in each category
summary = data["category"].value_counts()
print("Complaints by category:")
print(summary.to_string())

# 4. Save the results
data.to_csv("results.csv", index=False)
print("\nSaved the detailed results to results.csv")
