
import pandas as pd
from collections import Counter
import re

# Read log file
log_file = "system-logs.txt"  #selecting the file

log_entries = []
with open(log_file, "r") as file:
    for line in file: #Reading the entire file
        match = re.match(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (.+)", line.strip())
        if match:  #matching the regex pattern to extract timestamp, log level, and message
            timestamp, level, message = match.groups()
            log_entries.append([timestamp, level, message])

# Convert to DataFrame
df = pd.DataFrame(log_entries, columns=["timestamp", "level", "message"])  #Putting the data into a table df for easier analysis
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Count errors in the last 30 seconds
error_counts = Counter(df[df["level"] == "ERROR"]["timestamp"].dt.floor("30s"))

# Threshold for detecting an anomaly (too many errors in a short time)
threshold = 3

# Detect error spikes
#Condition to check if the error count exceeds the threshold and print an alert if it does
for time, count in error_counts.items():
    if count > threshold:
        print(f"🚨 Anomaly detected! {count} ERROR logs in 30 seconds at {time}")

# Show logs with anomalies
print("\nFull Log Analysis:")
print(df)
#but this overall script is only checking on error and not detecting any anamolies just reporting every events as errors