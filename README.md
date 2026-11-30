# Smart Doorbell Prototype

Simulated smart doorbell backend - Production Project prototype, security testing of controls.

## Overview

Simulated backend for a cloud-connected smart doorbell, built to investigate authentication,
authorisation and session-handling vulnerabilities, based on Ring as a case study.

## Research Question

To what extent do selected authentication and API authorisation controls prevent unauthorised
access to simulated smart-doorbell event data?

## Tech Stack

- Python / Django
- SQLite (development) - SQL database
- Burp Suite (planned security testing)

## Status

- Front-end / dashboard: in progress
- Device-event API and backend: in progress
- Security testing: planned (Semester B)

## Setup

1. pip install django
2. django-admin startproject doorbell_project
3. cd doorbell_project
4. python manage.py startapp events
5. python manage.py migrate
6. python manage.py runserver

## Notes

Development approach informed by concepts from prior coursework (AWE module), particularly
the models and migrations pattern and role-based dashboard structure, adapted here to
Python and Django rather than the Laravel and PHP stack used in AWE.

No real Ring device is tested at any stage. Only publicly documented behaviour informs the design.

Ethics approval: favourable opinion received.