# Ransomware and data leaks: a practical guide for organizations

**What actually stops attackers, in the order you should do it.**

Most organizations that get hit by ransomware or a data leak were not targeted because they were important. They were hit because something was easy to find: a login without two-factor authentication, a VPN that missed an update, a test server nobody remembered. Attackers scan the whole internet for these openings every day, automatically. Size doesn't protect you; being harder to break into than the next organization does.

The good news is that a short list of measures blocks most of these attacks, and most of them cost more attention than money. This guide gives you that list, in the order that makes the biggest difference first, plus what to do in the first hours if something goes wrong.

---

## How attackers get in

Incident reports keep showing the same few entry points:

1. **Stolen or guessed passwords.** Passwords leak in other breaches, get phished or are simply reused. Without two-factor authentication, one password is enough to log in to email, the VPN or a cloud admin panel.
2. **Unpatched systems on the internet.** VPN gateways, firewalls, remote-desktop servers, file-transfer tools and web applications with a known vulnerability. Once a flaw is published, attackers often start exploiting it within days.
3. **Phishing.** An email that gets someone to enter their password on a fake login page, approve a sign-in prompt, or open a file that installs malware.
4. **Forgotten assets.** An old website, a staging environment, an exposed database or a storage bucket that was set up for a project and never removed. What you don't know you have, you don't patch.
5. **Suppliers.** An IT provider, software vendor or partner with access to your systems. Their breach becomes yours.

Once inside, attackers usually take their time. They look for admin accounts, copy your data, and delete or encrypt your backups before they launch the ransomware. That's why modern ransomware is almost always a data leak as well: even if you can restore everything, they threaten to publish what they took.

---

## The ten measures that matter most

### This week

**1. Turn on two-factor authentication everywhere that faces the internet.**
Start with email, remote access (VPN, remote desktop), cloud admin portals and your accounting and banking software. Prefer an authenticator app, a passkey or a hardware key over SMS. For admin accounts, use phishing-resistant methods such as passkeys or security keys.

*Check:* can anyone, anywhere, log in to any of your systems with only a password? If yes, that's your first job.

**2. Find out what you expose to the internet.**
Make a list of every domain, subdomain, IP address and service that is reachable from outside: websites, mail servers, VPNs, portals, test environments. Ask your IT provider and your web agency, and check which subdomains appear in public certificate logs (crt.sh shows them for free). You can't protect what you don't know exists.

*Check:* does someone in your organization own this list, and when was it last updated?

**3. Patch internet-facing systems first, and fast.**
Not everything can be patched at once. Put VPNs, firewalls, remote-access tools, mail servers and web applications at the top of the list. When a critical vulnerability in one of them is published, treat it as urgent: days, not weeks. The US agency CISA keeps a free public list of vulnerabilities that are being exploited right now (the Known Exploited Vulnerabilities catalog). If something you run is on it, patch it today.

*Check:* who gets told when a critical update comes out for your firewall or VPN, and how quickly is it installed?

### This month

**4. Make backups that ransomware can't reach.**
Attackers look for your backups and delete them first. Follow the 3-2-1 rule: three copies of your data, on two different types of storage, with one copy offline or immutable (a backup that can't be changed or deleted for a set period, even by an admin). Keep backup admin accounts separate from your normal accounts, with their own two-factor authentication.

*Check:* when did you last restore a full system from backup, and how long did it take? A backup you've never restored is a hope, not a plan.

**5. Limit admin rights.**
Everyday work should happen on accounts without admin rights. Give admin access only to the people who need it, use separate admin accounts for them, and remove accounts of people who have left, on their last day. Do the same for suppliers: their access should be personal, limited to what they need, and protected with two-factor authentication.

*Check:* how many people can change settings in your email platform, your cloud environment or your domain registration? Can you name them all?

**6. Protect your email domain.**
Set up SPF, DKIM and DMARC for every domain you own, including the ones you don't send email from. These three DNS records tell other mail servers which emails really come from you, so criminals can't easily send invoices or payment requests in your name. Move DMARC to a "reject" policy once your own email passes the checks.

*Check:* look up your domain in any free DMARC checker. If it says "p=none" or finds no record, it's not protecting you yet.

### This quarter

**7. Train people to report, not just to recognize.**
No training stops every phishing email. What matters more is that people report suspicious messages quickly and without fear, including when they already clicked. A report in the first ten minutes can stop an attack; silence for a week usually can't. Make reporting one click, thank people who do it, and never punish someone for an honest mistake.

**8. Write a one-page incident plan.**
Who decides, who calls whom, and what gets shut down first? Write down the phone numbers of your IT provider, your cyber insurer, a specialist incident response company and your lawyer, and keep a printed copy: in a ransomware attack, your email and files may be gone. Practise it once a year with a short tabletop exercise (talking through a scenario around a table).

**9. Know your legal notification duties.**
- **Personal data breach (GDPR):** notify the Autoriteit Persoonsgegevens within 72 hours of becoming aware of a breach that risks people's rights, and tell the affected people directly when the risk is high.
- **Cyberbeveiligingswet (NIS2):** if your organization falls under the Dutch NIS2 law, a significant incident needs an early warning to the authorities within 24 hours, a notification within 72 hours and a final report within a month. Under this law, your board is responsible for approving and overseeing your security measures.
- **Customers and contracts:** many contracts require you to inform customers about incidents within a set time. Check your largest contracts now, not during an incident.

**10. Test from the outside, regularly.**
Your systems change every week: new websites, new cloud services, new software versions, newly discovered vulnerabilities. A test once a year shows one moment in time. Regular external testing shows what an attacker sees today, before they act on it.

---

## If you're hit: the first hours

1. **Disconnect, don't switch off.** Take affected systems off the network (unplug the cable, turn off Wi-Fi), but leave them running. Memory and logs hold evidence that investigators need.
2. **Call for help early.** Contact your IT provider, your cyber insurer (many have a 24/7 incident line and require you to call them first) and, if needed, a specialist incident response company.
3. **Protect your backups.** Disconnect backup systems if they are still intact, and change the passwords of backup and admin accounts from a clean device.
4. **Communicate from a safe channel.** Assume your email is being read. Use phones or a separate messaging group.
5. **Start the clock on notifications.** Write down when you became aware of the incident. The 72-hour GDPR deadline, and the 24-hour NIS2 early warning if it applies, start from there.
6. **Report it to the police.** Filing a report (aangifte) helps investigations and is often required by your insurer.
7. **Check for a free decryptor.** The No More Ransom project (nomoreransom.org), run by police and security companies, offers free decryption tools for many ransomware families.
8. **Think hard before paying.** Paying doesn't guarantee you get your data back or that it won't be published, and it marks you as a target that pays. Discuss it with your insurer, lawyer and incident responders before any contact with the attackers.

---

## Ten questions to ask your IT provider

Most organizations outsource part or all of their IT. These questions show quickly whether the basics are covered:

1. Which of our accounts can log in without two-factor authentication?
2. Do you have a complete list of everything we expose to the internet?
3. How quickly do you install critical updates on our firewall, VPN and servers?
4. Do we have an offline or immutable backup, and when did you last test a full restore?
5. Who has admin rights in our environment, including your own staff?
6. How is your own access to our systems secured?
7. Are SPF, DKIM and DMARC set up correctly for all our domains?
8. What happens, step by step, if you find ransomware on one of our machines at 2 a.m.?
9. Which logs do you keep, and for how long?
10. When were our systems last tested from the outside, and what was found?

A good IT provider will welcome these questions. If the answers are vague, that's an answer too.

---

## Quick checklist

| Measure | Done? |
| --- | --- |
| Two-factor authentication on email, remote access and admin portals | ☐ |
| Up-to-date list of all internet-facing domains, subdomains and services | ☐ |
| Critical updates on internet-facing systems installed within days | ☐ |
| Offline or immutable backup, with a full restore tested this year | ☐ |
| Separate admin accounts, and leavers removed on their last day | ☐ |
| Supplier access personal, limited and protected with two-factor authentication | ☐ |
| SPF, DKIM and DMARC (policy "reject") on all domains | ☐ |
| One-click reporting of suspicious emails, and no blame for mistakes | ☐ |
| One-page incident plan, printed, with phone numbers | ☐ |
| Notification duties (GDPR, NIS2, contracts) known and written down | ☐ |
| Regular testing of what attackers can see from the outside | ☐ |

---

## How Fortivy helps

Measures 2, 3, 6 and 10 have one thing in common: they're about what your organization looks like from the internet. That's exactly what Fortivy checks, every month.

- **We map what you expose,** including the subdomains, test servers and forgotten services that nobody has on their list.
- **We test it the way attackers do,** with the same automated techniques, but only on assets you have verified as yours and with your written permission.
- **We remove the noise.** AI filters out false alarms, and a security analyst checks every critical finding before it reaches you.
- **You get a clear monthly report:** what we found, how serious it really is, and how to fix it for your specific systems. It's written so your IT provider can act on it and your auditor, insurer or customer can read it.

Start with a free exposure check at **fortivy.com**: enter your domain and see what an attacker can find about you, without us sending a single packet to your systems.

*Fortivy is a Dutch company. Your data stays in the EU.*
