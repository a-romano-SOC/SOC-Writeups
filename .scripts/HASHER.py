# Runs a Splunk query for the file's process-creation event (Sysmon EventCode 1)
# and prints every hash (MD5, SHA256, IMPHASH) from the Hashes field, labelled.

# Yes, I vibecoded this script. Thx Claude. 

# It basically connects to the client after filling your credentials, then runs a query to show you all HASHES associated to one file in your terminal. 

import getpass
import splunklib.client as client
import splunklib.results as results

host = input("Splunk host (IP or hostname): ")
username = input("Splunk username: ")
password = getpass.getpass("Splunk password: ")

service = client.connect(host=host, port=8089, username=username, password=password)

query = ('search index=botsv1 sourcetype=xmlwineventlog EventCode=1 '
         'CommandLine="3791.exe" | table _time, CommandLine, Hashes') #Changing this values would allow you to search in another .exe, event code, sourcetype, etc.

job = service.jobs.oneshot(query, output_mode="json", count=0)

for row in results.JSONResultsReader(job):
    if not isinstance(row, dict):
        continue
    raw = row.get("Hashes", "")
    if not raw:
        print("No Hashes field found.")
        continue
    hashes = {}
    for pair in raw.split(","):
        if "=" in pair:
            algo, value = pair.split("=", 1)
            hashes[algo.strip()] = value.strip()
    print(f"\nFile: {row.get('CommandLine','').strip()}")
    for algo, value in hashes.items():
        print(f"  {algo:<10} {value}")
