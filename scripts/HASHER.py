# This scripts replaces the type of encryption looked for in Splunk query's, replacing the MD5 field. 
# Eg:
# 'index=botsv1 "3791.exe" sourcetype="xmlwineventlog" EventCode=1 CommandLine="3791.exe" `*MD5*`', replacing the the md5 filed by other types of encryption
