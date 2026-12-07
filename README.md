# Python Port Scanner

A multithreaded TCP port scanner with banner grabbing, built in Python
as a learning project.

## Features
- Scans a custom range of TCP ports
- Multithreaded for fast scans
- Grabs service banners where available
- Saves results to a text file

## Usage
python scanner.py <target> [-s START] [-e END] [-t THREADS] [-o OUTPUT]

Example:
Port 8000 is open - HTTP/1.0 200 OK | Server: SimpleHTTP Python/3.15.2 | Date: Mon, 07 Dec 2026 01:50:02 GMT

## Example output
Port 8000 is open - HTTP/1.0 200 OK | Server: SimpleHTTP Python/3.15.2

## What I learned
Ports listen to your machine and those that communicate with plain text and reveal its software and version through what is called a "banner". This piece of info is important for pen-testers to identify vulnerabilities. The port scanner handles finding open ports and identifying it.

## Legal and ethical use
Only scan systems you own or have written permission to test.
I tested this on my own machine (localhost)

## Future improvements
- UDP scanning
- Smarter service detection probes
- Export to JSON or CSV