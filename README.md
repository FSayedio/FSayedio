<p align="center">
  <img src="assets/banner.svg" width="840" alt="Farhan Sayed. I build small tools that make networks and systems easier to see.">
</p>

I'm a network analyst at Etisalat UAE, where I've worked in network operations since 2021. I hold a Bachelor of Computer Science from the University of Wollongong in Dubai.

What happened on the network in the last ten seconds? That's harder to answer than it should be. In my own time I build small open-source tools that answer it.

## How I build, in one example

The quickest way to explain how I work is to walk through one project. [Flowreel](https://github.com/FSayedio/flowreel) replays a recorded packet capture in the terminal, so you can watch what happened and when.

<p align="center">
  <img src="assets/slide-1.svg" width="840" alt="Slide 1 of 3. One tool, one job: an open-source library names each connection, and Flowreel replays them in order.">
</p>

**One tool, one job.** Flowreel does one thing: it replays. Working out what each connection is, whether it's a video call or a web page, is a hard problem that an open-source library already solves well. Flowreel leaves that job where it belongs and takes the result as its starting point. Small tools with one clear job are easier to trust, test and replace.

<p align="center">
  <img src="assets/slide-2.svg" width="840" alt="Slide 2 of 3. Add only what is missing: a flat table with one row per connection becomes a timeline that replays the connections in order.">
</p>

**Add only what is missing.** That library hands back a table with one row per connection. It tells you what was on the network, but not the order things happened in. Flowreel adds the missing part: a timeline you can play, pause and step through, with long idle gaps shortened so you aren't left waiting.

<p align="center">
  <img src="assets/slide-3.svg" width="840" alt="Slide 3 of 3. Nothing ships untested: a change is proposed, tests run automatically every time, and only then is a release published to PyPI.">
</p>

**Nothing ships untested.** Every change to Flowreel runs through automated tests before it can be released. The tests cover the timeline, the filters and the terminal screen itself, so a change that breaks any of them is caught before anyone installs it. Releases go to PyPI, where it installs with one command.

My other projects follow the same three rules. They're listed below.

## What I work with

These are the things I use often enough to explain and debug.

| Area | Day to day |
| --- | --- |
| Networks | TCP/IP, DNS and HTTP troubleshooting, packet and flow analysis, Wireshark, tcpdump |
| Automation | Python, Bash, pytest, packaging for PyPI |
| Platforms | Linux, Docker, Kubernetes, PostgreSQL, Grafana, GitHub Actions |

Find me on [LinkedIn](https://www.linkedin.com/in/farhansayed98).
