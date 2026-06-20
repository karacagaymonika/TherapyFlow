# TherapyFlow

## Overview

TherapyFlow is a portfolio project built with Python and Streamlit that demonstrates a therapist case-management system using fictional data only.

The goal of the project is to showcase how therapy practices could manage clients, appointments, session notes, follow-up actions, and case history in a secure and organised environment.

This application is a demonstration project and does not contain real client data.

---

## Live Demo

Streamlit Application:

https://karacagaymonika-therapyflow-app-y709rz.streamlit.app/

GitHub Repository:

https://github.com/karacagaymonika/TherapyFlow

---

## Features

### Dashboard

* Professional therapy-focused dashboard
* Appointment overview
* Active client metrics
* Upcoming appointments
* Session statistics
* Calming TherapyFlow water-inspired design

### Interactive Calendar

* Clickable calendar dates
* Appointment indicators
* Daily appointment view
* Monthly navigation

### Client Management

* Client profiles
* General client notes
* Contact information
* Assigned therapist
* Active/inactive status
* Search and filtering

### Meeting Management

* Create new meetings
* Session notes
* Follow-up actions
* Next steps tracking
* Meeting status management
* Complete meeting history

### Voice Notes Workflow (Demo)

* Voice note recording interface
* Audio upload support
* Editable transcription workflow
* Meeting-linked transcription storage
* Therapist review before saving

### Role-Based Access (Demo)

* Admin role
* Therapist role
* Read-only role

### Audit Log

* Record creation tracking
* Record update tracking
* Archive tracking
* Demonstrates traceability and accountability

### Archive Management

* Archive clients
* Archive meetings
* Preserve historical records
* Non-destructive record management

---

## Technology Stack

### Frontend

* Streamlit

### Backend

* Python

### Data Handling

* Pandas

### Version Control

* Git
* GitHub

### Deployment

* Streamlit Community Cloud

---

## Project Structure

```text
TherapyFlow
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Current Data Storage

The current MVP stores information using Streamlit Session State.

This allows demonstration of application functionality but does not provide permanent storage.

Data resets when the application session is restarted.

---

## Planned Future Enhancements

### Database Integration

* Supabase
* PostgreSQL
* Persistent storage

### Authentication

* User login
* User management
* Secure access controls

### Advanced Voice Notes

* Speech-to-text transcription
* AI-assisted note generation
* Session summary generation

### Reporting

* Therapist workload dashboard
* Appointment statistics
* Client progress reporting

### Calendar Improvements

* Enhanced appointment visualisation
* Colour-coded appointment types
* Improved scheduling experience

---

## Disclaimer

This project uses fictional data only.

TherapyFlow is a portfolio demonstration project and is not intended for use with real therapy, healthcare, medical, or patient records.

The application was built for learning, portfolio development, and demonstration purposes.

---

## Author

Monika Karacagay

Aspiring AI & Data Science student, Python learner, and builder of practical business-focused software solutions.

Projects:

* InvoiceAI / StockFlow
* Document Control AI Assistant
* TherapyFlow
