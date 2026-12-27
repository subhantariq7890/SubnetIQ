# SubnetIQ — IPv4 Subnet Calculator

![Python](https://img.shields.io/badge/Python-3.10+-black?logo=python&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-black?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-black?logo=css&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-black?logo=javascript&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Cross--Platform-black)

## Project Overview

SubnetIQ is a local IPv4 subnet calculator and network analysis tool built using Python, HTML, CSS, and JavaScript.

The application helps networking students, IT professionals, and cybersecurity enthusiasts calculate subnet information, understand IP addressing, and design private networks through a clean black-and-white dark interface.

## Application Preview

![SubnetIQ Dashboard](screenshots/subnetiq-preview.png)

## Features

- IPv4 address validation
- CIDR prefix calculation
- Subnet mask conversion
- Wildcard mask calculation
- Network and broadcast address identification
- First and last usable host calculation
- Total and usable IP address calculation
- Private, public, and special-use IP identification
- Interactive binary network and host visualization
- Support for /31 and /32 networks
- Copyable network reports
- Responsive black-and-white dark interface
- Local processing without external APIs

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend and calculation engine |
| HTML5 | Application structure |
| CSS3 | Responsive dark interface |
| JavaScript | Interactive functionality |
| Python ipaddress | IPv4 network calculations |
| HTTP Server | Local web application hosting |
| Unittest | Automated testing |
| VS Code | Development environment |
| GitHub | Version control and documentation |

## Installation and Setup

### Requirements

- Python 3.10 or newer
- Visual Studio Code
- Web browser

No additional Python packages are required.

### Run the Application

1. Download or clone the repository.
2. Open the SubnetIQ project folder in VS Code.
3. Open a new terminal.
4. Execute the following command:

```powershell
py main.py
```

Alternatively:

```powershell
python main.py
```

5. Open the following address in your browser:

```text
http://127.0.0.1:8765
```

6. Press Ctrl+C in the terminal to stop the application.

## Network Calculation Example

The following example uses an IPv4 address from my planned isolated cybersecurity home lab.

### Input

```text
IP Address: 192.168.100.10
CIDR: /24
```

### Output

| Network Property | Result |
|---|---|
| Network CIDR | 192.168.100.0/24 |
| Subnet Mask | 255.255.255.0 |
| Wildcard Mask | 0.0.0.255 |
| Network Address | 192.168.100.0 |
| Broadcast Address | 192.168.100.255 |
| First Usable Host | 192.168.100.1 |
| Last Usable Host | 192.168.100.254 |
| Total Addresses | 256 |
| Usable Hosts | 254 |
| Network Bits | 24 |
| Host Bits | 8 |
| Address Type | Private (RFC 1918) |

## Binary Visualization

SubnetIQ displays the 32-bit binary representation of IPv4 addresses and subnet masks while visually separating network bits from host bits.

```text
IPv4 Address:
11000000.10101000.01100100.00001010

Subnet Mask:
11111111.11111111.11111111.00000000
```

This feature helps users understand subnet boundaries and binary representation.

## Command-Line Mode

SubnetIQ also supports calculations directly from the terminal without opening the graphical interface.

```powershell
py main.py --cli 192.168.100.10/24
```

## Automated Testing

Run the automated tests using:

```powershell
py -m unittest discover -s tests -v
```

The test suite covers:

- Standard IPv4 subnet calculations
- Invalid IPv4 addresses
- Invalid subnet masks
- /0 network calculations
- /31 point-to-point networks
- /32 host routes
- Private and special-use IP addresses
- Binary representation
- Backend API functionality
- Invalid API requests
- Restricted file access
- Static file delivery

## Project Structure

```text
SubnetIQ/
├── main.py
├── subnet_calculator.py
├── static/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── tests/
│   ├── test_subnet_calculator.py
│   └── test_server.py
├── screenshots/
├── README.md
└── .gitignore
```

## Security and Privacy

SubnetIQ processes subnet calculations locally on the user's computer. The application does not scan networks, collect personal data, or send IP addresses to external services.

The local web server is bound to the loopback address, 127.0.0.1.

## Skills Demonstrated

- TCP/IP Networking
- IPv4 Addressing
- CIDR and Subnetting
- Binary Number Representation
- Python Programming
- Frontend Development
- Backend Development
- API Communication
- Input Validation
- Automated Software Testing
- Technical Documentation

## Future Improvements

- IPv6 subnet calculator
- Variable Length Subnet Masking (VLSM)
- Subnet planning and visualization
- Exportable PDF network reports
- Calculation history
- Network addressing practice exercises

## Author

**Subhan Tariq**

Computer Systems Technology  
Concentration: Networking and Security  
New York City College of Technology — CUNY

Interests: Cybersecurity, Network Engineering, Information Technology, and Software Development.