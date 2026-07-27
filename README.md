\# 🛡 CyberGuard - Cybersecurity Incident Management System



\## Project Overview



CyberGuard is a secure cybersecurity incident management system developed using Flask. It allows users to report, track, and manage cybersecurity incidents while providing administrators with tools to investigate, monitor, and respond to security reports.



The system demonstrates secure web application development practices including authentication, authorization, incident management, audit logging, and security monitoring.



\---



\# Project Objectives



The objectives of CyberGuard are:



\- Provide a platform for reporting cybersecurity incidents.

\- Allow security teams to investigate and manage reported incidents.

\- Implement secure authentication mechanisms.

\- Apply Role-Based Access Control (RBAC).

\- Protect user information and system resources.

\- Maintain security activity records.

\- Improve incident response management.



\---



\# System Roles



\## User



Users can:



\- Register an account.

\- Login securely.

\- Manage their profile.

\- Change passwords.

\- Report cybersecurity incidents.

\- Upload incident evidence.

\- View their own incidents.

\- Delete their own reports.

\- Receive notifications when incident status changes.



\## Administrator



Administrators can:



\- Access the admin dashboard.

\- View all reported incidents.

\- Review incident details.

\- Update incident status.

\- Add investigation notes.

\- Monitor audit logs.

\- View incident statistics and charts.



\---



\# Main Features



\## Authentication System



CyberGuard provides:



\- Secure registration.

\- Secure login.

\- Password hashing using Flask-Bcrypt.

\- Password validation rules.

\- Session-based authentication.

\- Password reset functionality.



\---



\## Incident Management



Users can:



\- Create incident reports.

\- Select incident categories.

\- Set severity levels.

\- Add descriptions.

\- Upload evidence.

\- Track report progress.



Administrators can:



\- Review submitted incidents.

\- Investigate security reports.

\- Update incident status.



Available statuses:



\- Open

\- Investigating

\- Resolved



\---



\## Dashboard System



\### User Dashboard



The user dashboard provides:



\- Personal incident reports.

\- Incident status tracking.

\- Notifications.

\- Profile access.



\### Admin Dashboard



The admin dashboard provides:



\- Total users count.

\- Total incidents count.

\- Open incidents.

\- Resolved incidents.

\- Incident severity statistics.

\- Incident charts.

\- Security audit logs.



\---



\# Security Implementation



CyberGuard implements several cybersecurity controls.



\## Authentication Security



Implemented:



\- Password hashing with Bcrypt.

\- Password complexity requirements.

\- Secure password verification.

\- Session management.



\---



\## Authorization Security



Role-Based Access Control (RBAC) is implemented.



Users:



\- Cannot access admin pages.

\- Cannot view other users' incidents.

\- Can only manage their own reports.



Administrators:



\- Can manage all incidents.

\- Can investigate security reports.

\- Can update incident information.



\---



\## Application Security



Implemented:



\- CSRF protection using Flask-WTF.

\- Secure session configuration.

\- Input validation.

\- Access control checks.

\- Secure password storage.



\---



\## Security Monitoring



Implemented:



\- Audit logging.

\- User activity tracking.

\- Incident status notifications.



\---



\# Technology Stack



\## Backend



\- Python

\- Flask Framework

\- SQLAlchemy ORM



\## Database



\- SQLite



\## Frontend



\- HTML5

\- CSS3

\- Bootstrap 5

\- JavaScript

\- Chart.js



\## Security Libraries



\- Flask-Bcrypt

\- Flask-WTF CSRF Protection



\---



\# System Architecture

Users

|

|

Flask Application

|

|-------------------------

| | |

Authentication Incident Admin

Module Module Module

|

Database

|

SQLite





\---



\# Project Structure





CyberGuard/



├── app.py

├── config.py

├── database.py

├── extensions.py

├── requirements.txt

├── README.md

│

├── models/

│ └── models.py

│

├── routes/

│ ├── auth.py

│ └── incidents.py

│

├── templates/

│

├── static/

│ └── css/

│

├── uploads/

│

└── instance/

└── cyberguard.db





\---



\# Installation Guide



\## Clone Repository





git clone <repository-url>





\## Navigate Into Project





cd CyberGuard





\## Create Virtual Environment





python -m venv venv





\## Activate Virtual Environment



Windows:





venv\\Scripts\\activate





\## Install Dependencies





pip install -r requirements.txt





\## Run Application





python app.py





Application URL:





http://127.0.0.1:5000





\---



\# Database Design



\## User Table



Stores:



\- User ID

\- Full name

\- Email address

\- Password hash

\- Role



\---



\## Incident Table



Stores:



\- Incident ID

\- Title

\- Category

\- Description

\- Evidence

\- Severity

\- Status

\- User information

\- Date created



\---



\## Incident Notes Table



Stores:



\- Investigation notes.

\- Admin actions.

\- Incident updates.



\---



\## Audit Log Table



Stores:



\- Login activities.

\- Administrative actions.

\- Security events.



\---



\## Notification Table



Stores:



\- Incident status updates.

\- User notifications.



\---



\# Testing Results



| Test | Result |

|---|---|

| User Registration | Passed |

| Password Hashing | Passed |

| Login Authentication | Passed |

| Admin Authentication | Passed |

| Role-Based Access Control | Passed |

| CSRF Protection | Passed |

| Audit Logging | Passed |

| Incident Notifications | Passed |

| User Report Deletion | Passed |



\---



\# Future Improvements



Future improvements include:



\- Multi-factor authentication.

\- Email notifications.

\- SIEM integration.

\- Threat intelligence feeds.

\- AI-based incident classification.

\- Cloud deployment.

\- Advanced analytics.



\---



\# Author



Priscilla Nartey



Cybersecurity Student



\---



\# Project Purpose



CyberGuard was developed as a cybersecurity portfolio project demonstrating secure web application development, incident response management, authentication security, and access control implementation.



\---



\# License



This project was developed for educational and cybersecurity portfolio purposes.



