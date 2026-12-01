*This project has been created as part of the 42 curriculum by pmarcos-.*

# NetPractice

## Description

NetPractice is a bunch of small networking puzzles. Each level shows you a broken network and you have to fix it by tweaking IPs, masks, gateways and routes until everything can talk to each other. There are 10 levels, and the goal is basically to actually get how TCP/IP addressing works instead of just guessing.

## Instructions

**Run the training interface**

1. Download the project files from the intra and extract them anywhere.
2. Inside that folder, run:
   ```sh
   ./run.sh
   ```
   It starts a local web server and opens the page in your browser.
3. If `run.sh` doesn't work, just do it by hand:
   ```sh
   python3 -m http.server 49242
   ```
   and open `http://localhost:49242`.

**Play & export**

- Put your login in the field on the home page (important, don't skip it).
- Fix each level and hit **Check again** to see if it works. The logs at the bottom tell you what's wrong.
- Before going to the next level, click **Get my config** to download that level's config.

**Submission**

- The 10 exported config files (one per level) go at the **root of this repo**.
- Nothing else is needed apart from this README.

## Resources

Concepts I had to learn for this:
- TCP/IP addressing (IPv4, network vs host part)
- Subnet masks and CIDR notation (`/24`, `/30`...)
- Default gateways
- Routers vs switches and how routing tables work
- The OSI model (mostly layers 2 and 3)
- Private and reserved IP ranges

Stuff I used:
- [Cisco – IP Addressing and Subnetting for New Users](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13788-3.html)
- [Wikipedia – Subnetwork](https://en.wikipedia.org/wiki/Subnetwork)
- [Wikipedia – OSI model](https://en.wikipedia.org/wiki/OSI_model)
- [RFC 1918 – Private address space](https://datatracker.ietf.org/doc/html/rfc1918)
- [Subnet calculator](https://www.calculator.net/ip-subnet-calculator.html) to double-check my math while practicing

**How I used AI:** I used AI to explain concepts I didn't get at first (masks, why a gateway has to be in the same subnet, how routes pick the next hop) and to help me write this README. I solved all the levels myself and checked everything with peers. No AI for the configs.