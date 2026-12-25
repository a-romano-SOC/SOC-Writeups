# Traffic capture and Log analysis

## Introduction: 
The objective of this lab is mainly to detect evidence of an attack in the logs stored in a target machine. Since I know the type of attack I'll be receiving, I will explain this lab from the point of view of someone who suspects an attack, but still doesn't know the method. Although, it is a fair first step to check the auth logs in particular and most people would probably try them as one of their first places to check, so I will just show a few review on how else would I handle it. This vulnerability is usually found in many remote access endpoints, so it is a normal place to start an attack. For this, I will install openssh and enable it for this lab.

### Setup
Kali Linux - Attacker using hydra to brute-force an user through SSH
Ubuntu Desktop - Target from where the logs will be analyzed from with openSsh.


### System Info
- Target System: Ubuntu Desktop

## Attack Info
- Vector: Ssh2
- Entry Method: Brute-Force Attack
- Attacker IP: 192.168.56.102
- Status: Failed

### Summary

#### Resources developed for this lab.

### Timeline

00:00 | I start Hydra in Kali with the following command:

```bash
hydra -l agus -P /usr/share/wordlists/rockyou.txt 192.168.56.101 ssh -t 4
```

<img width="629" height="255" alt="image" src="https://github.com/user-attachments/assets/972d562a-1c6f-43c4-9131-48f61300863f" />

00:05 | I run `ls /var/log` to see the available logs and start analyzing them to find any suspicious activity on the target.

<img width="625" height="244" alt="image" src="https://github.com/user-attachments/assets/4ecce74f-ec68-416f-bc3e-c96bc1cdef88" />

00:07 | As I mentioned, `auth` would be one of the first places to look, but you can also find evidence of other types of attacks by checking elsewhere:

1) Trying to read `btmp` for the last failed login attempts shows nothing, so this information is stored somewhere else on this system.

<img width="636" height="526" alt="image" src="https://github.com/user-attachments/assets/cd692a05-2d81-4fcf-b184-de7e0bd913e6" />

2) I confirm the existence of `system.journal` and start going through its logs.

<img width="639" height="60" alt="image" src="https://github.com/user-attachments/assets/6ad13ff4-fdf0-4fe1-8379-b2e30626154c" />

I use `journalctl` to read all system logs and look specifically for the keywords and time frame I am interested in.

<img width="1255" height="355" alt="image" src="https://github.com/user-attachments/assets/b3a70d15-dec9-43ce-b8e6-840969dd4fcd" />

I confirm many warnings of maximum authentication attempts against a user, revealing not only the attacker's IP but also the attack port and vector (ssh2).

With that alone, I could add a firewall rule to block anything from that IP, begin a password-reset process for the user, and investigate what else I can find about this IP — to see whether it's hiding as part of a larger attack or is one of multiple IPs.

However, the normal route is still going directly to the `auth.log` to begin with, since many attacks target authentication credentials. In this case, running `cat /var/log/auth.log` should be enough, and as we can see we also get a lot of the same information, but with more surrounding context.

<img width="1397" height="406" alt="image" src="https://github.com/user-attachments/assets/4564b595-1762-44d5-8108-11cfc519997d" />

Finally, this filters the log to confirm whether a successful attempt was made:

```bash
sudo cat /var/log/auth.log | grep -E "Failed password|Accepted password"
```
### Actions taken
- Added a rule to exclude the attackers found IP traffic
- Started a password reset process with user affected
- Started investigation on the IP to see what else is to find.

### Actions suggested
- Reinforce password security policies with staff to promote strong passwords.

### Conclusion

It is important to know alternatives to the paths you first take. In this case, for example, knowing to move from an empty btmp to the system.journal or auth.log was crutial to eventually find something of use. 
