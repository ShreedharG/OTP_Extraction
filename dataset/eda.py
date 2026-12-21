import pandas as pd
import os

path = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(
    os.path.join(path, "OTP_dataset.csv"),
    dtype={"expected_otp": str},
    keep_default_na=False
)

print("Length of dataset: " + str(len(data)))
print(data.columns)
for col in data.columns:
    print(f"{col}: {data[col].dtype}")

print("\nNegative messages: " + str((data['expected_otp'] == '').sum()))

print("Unique messages: " + str(data['text'].nunique()))
# Unique messages: 1176 out of 1206 -> highly unique set.

positive_otp_count = data[data['expected_otp'] != '']
otp_sizes = {}

for otp in positive_otp_count['expected_otp']:
    otp_length = len(str(otp))

    if otp_length in otp_sizes:
        otp_sizes[otp_length] += 1
    else:
        otp_sizes[otp_length] = 1

otp_sizes = pd.DataFrame(
    list(otp_sizes.items()),
    columns=['OTP size', 'Frequency']
)

print(otp_sizes)
# The vast majority of OTPs are 6 digits long, with a few being 4 or 5 digits long. 


valid_otp_count = 0
invalid_otp_count = 0

import re
def normalise_text(text):
    # Remove all non-alphanumeric characters and convert to lowercase
    return re.sub(r'[^a-zA-Z0-9]', '', text).lower()

for _, otp in positive_otp_count.iterrows():
    msg = otp['text']
    expected = otp['expected_otp']

    if normalise_text(expected) in normalise_text(msg):
        valid_otp_count += 1
    else:
        invalid_otp_count += 1

print("\nOTP validation:")
print("Valid:", valid_otp_count)
print("Invalid:", invalid_otp_count)


# Print and inspect duplicate messages
duplicate_messages = data[data.duplicated(subset=['text'], keep=False)]
print("\nDuplicate messages' OTPs:")
print(duplicate_messages['expected_otp'])
print("Number of duplicate messages: " + str(len(duplicate_messages)))