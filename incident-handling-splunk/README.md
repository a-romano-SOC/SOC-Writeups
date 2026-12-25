From https://tryhackme.com/room/splunk201

# System Info
- **IP attacker:** 10.65.97.23
- **Lab VM IP:** 10.65.177.184
- **Dataset:** BOTSv1
- **Suspect IP:** 40.80.148.42
- **Brute-Force IP:** 23.22.63.114
- **Server IP:** 192.168.250.70
- **Network Threat Detection:** Suricata

# Attack Info
- **CVE:** CVE-2014-6271
- **Entry Method:** Brute Force Attack
- **File installed:** 3791.exe
  - **Type:** Trojan
  - **MD5 hash:** AAE3F5A29935E6ABCC2C2754D12A9AF0
- **Alias:** ab.exe
- **Malware Type:** Trojan
- **Hostname:** prankglassinebracket.jumpingcrab.com
- **DNS finds:** po1s0n1vy.com → lillian.rose@po1s0n1vy[.]com
- **Associated threat with 23.22.63.114:** MirandaTateScreensaver.scr.exe


## Summary
A deface attack was deployed at the client's web server. After reading the report, I started looking for the suspicious logs mentioned in the brief and found alerts from Suricata about a registered type of attack classified CVE-2014-6271, used to scan the server.  I continued searching for other type of abnormal traffic and found out a lot of attemps to login to the admin page of our CMS, Joomla. This was a clear sign of a Brute Force Attack, so I began following the IP to find out more information about it. This research ended up with a hostname associated with a server and an email, which could be traced back to an associated treath called: MirandaTateScreensaver.scr.exe. 

### Resources developed for this lab.
- [HASHER.py](../scripts/HASHER.py) — Python script that queries Splunk and prints every hash (MD5, SHA256, IMPHASH) associated with a file. Written for a standalone Splunk instance with the BOTSv1 data loaded.
## Timeline
00:00 | Identifying the compromised website based on report http://www.imreallynotbatman.com. Identified the protocol: http.  This tells me it will be displaying in port 80 for non-encrypted web traffic

00:01 | Took notes from the suggested Interesting log Sources in the report, making a cheatsheet of them to have at hand. See *Images/CheatSheet interesting log sources.png*

00:05 | Started investigation by filtering the search by date, index and the given Domain Name , this will allow me to reduce the noise and focus on the proper traffic that im looking for.


00:06 | I start looking for some of the relevant log in the diferent fields. This is where I start because I didn't find any other information relevant to the case. If I haven't had those recomendations, I would have started looking to the most relevant fields and pay attention to the logs about it

00:10 | Identified Suricata as the most updated log in different fields.

![screenshot](images/Pasted%20image%2020261222033411.png)
![screenshot](images/Pasted%20image%2020261222033427.png)
![screenshot](images/Pasted%20image%2020261222033439.png)

00:12 | Filtered by sourcetype to include suricata and added alert.signature and alert.signature_id to the fields so I could verify notifications from Suricata. This led me to a notification warning me about a possible Scripting Attempt. From reading the attempts of log in, I found Ip: 40.80.148.42 as a suspect, attempting to scan the server.


![screenshot](images/Pasted%20image%2020261222033838.png)

00:15 | After following the Top Value from the screen shot, I found out a lot of attempts of logging in with fractions of seconds. I also noticed the CVE-2014-6271 alert and researched about it. Find out is a Shellshock, an exploit that let attackers run commands

00:20 | Filtered by method to the admin login screen of Joomla to see the logs. Found a lot of attempts with the user=admin and a bunch of usual passwords. This confirms a Brute Force Attack

00:30 | After filtering by user agent and credentials we found out that the attacker came with the correct password for admin: batman. One minute after, a log in was found from the attackers ip. For the brute force, the IP was 23.22.63.114. 

00:45 | After tracking the activity, found a suspicious 3791.exe and saw that it got executed in the cmd. Also managed to find the MD5 HASH. I updated the findings field on top. I will proceed with Action on Objective phase


01:00 | After looking for the suricata logs with a src ip = server ip, we found the jpeg from the deface. We found the attackers host to be: prankglassinebracket.jumpingcrab.com. I susspect that this was the work of the 3791.exe, making the server request for external files to the host prankglassinebracket.jumpingcrab.com.

HTTP.URI..Injection rule sent by Firewall from attackers IP

01:15 | After following the prankglassinebracket.jumpingcrab.com domain, it was resolved an associated server called po1s0n1vy.com. It lead me to the following email:  lillian.rose@po1s0n1vy[.]com. 


01:30 | After looking after the ip 23.22.63.114 in ThreatMiner, we find one associated file with that IP. I ran it's HASH Value trough a detector and found a Malware asociated to it. It's name was MirandaTateScreensaver.scr.exe

## Conclusion
A brute-force attack was executed in our servers. After the first ShellShock vulnerability attacked failed, the attack continued using a script to attack the admin login page of Joomla. This prodcedure was successfull, as it allowed the attacker to instal a 3791.exe malware that lead to the deface of the site. Tracking the attack, an IP, Domain and possible identity of the attacker was stated. The problem was elevated to L2 to counter-meassure the attack
