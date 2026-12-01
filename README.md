# Beep AI

**Your AI-powered personal reminder and productivity assistant.**

Beep AI is a voice-first AI assistant designed to help people manage
everyday commitments through natural conversation. Users can create,
retrieve, update, and cancel reminders for meetings, birthdays, bills,
appointments, personal tasks, and other important events.

The long-term vision is to evolve Beep AI from an intelligent reminder
application into a proactive personal assistant with conversational
voice interactions, contextual suggestions, and integrations with
everyday services.

> **Project status:** Early development / planning

## Core vision

Instead of navigating multiple forms to create a reminder, users can
simply tell Beep AI what they need:

-   "Remind me to pay the electricity bill on the 10th."
-   "I have a meeting tomorrow at 1 PM."
-   "My mother's birthday is on February 15."
-   "Move my appointment to next Friday."
-   "What reminders do I have this week?"

Beep AI interprets the request, identifies the relevant details, asks
for clarification when information is missing or ambiguous, and performs
the requested action after appropriate validation and confirmation.

## Planned features

### Initial release

-   Create, view, update, and delete reminders using natural language.
-   Support different reminder categories, including meetings,
    birthdays, payments, appointments, and personal tasks.
-   Voice input with speech-to-text.
-   Date, time, priority, and recurrence support.
-   AI clarification and confirmation for ambiguous or consequential
    actions.
-   Scheduled local and push notifications.
-   A mobile interface for viewing and managing reminders.

### Future direction

-   Conversational voice responses and spoken reminders.
-   Daily and weekly briefings.
-   Meeting preparation and follow-up task extraction.
-   Context-aware suggestions and user preferences.
-   Calendar, email, and other service integrations.
-   A more proactive personal assistant experience.

## Proposed technology stack

  -----------------------------------------------------------------------
  Layer                               Technology
  ----------------------------------- -----------------------------------
  Mobile application                  Flutter / Dart

  Backend API                         Python / FastAPI

  AI orchestration                    LangGraph

  Language model                      To be selected

  Database                            PostgreSQL

  Background jobs                     Redis and a task queue / scheduler

  Notifications                       Firebase Cloud Messaging and
                                      platform-local notifications

  Voice capabilities                  Speech-to-text and text-to-speech
                                      integrations
  -----------------------------------------------------------------------

*The stack is a working proposal and may evolve during development.*

## High-level architecture

``` text
Flutter Mobile App
       |
       | HTTPS / JSON
       v
FastAPI Backend
       |
       +----------------------+
       |                      |
       v                      v
LangGraph Workflows      Application Services
       |                      |
       +----------+-----------+
                  |
                  v
              PostgreSQL

Background Scheduler / Job Queue
       |
       v
Notification Delivery
(FCM / APNs / Local Notifications)
```

The AI workflows interpret and coordinate user requests. Core business
logic and data validation remain in backend services. A separate
scheduling and notification system delivers reminders at the correct
times.

## Development principles

-   **Reliability first:** reminders must be stored and scheduled
    reliably.
-   **User control:** users should be able to review, modify, dismiss,
    or cancel reminders.
-   **Privacy and security:** protect personal data, authenticate
    requests, and enforce user-level access.
-   **Human confirmation:** ask before performing consequential or
    ambiguous actions.
-   **Modular architecture:** keep AI orchestration, business logic,
    data access, and notification delivery separate.
-   **Incremental development:** deliver a useful reminder application
    before expanding into a full personal assistant.

## Getting started

The project is currently in its planning and early development stage.
Setup instructions, environment variables, API documentation, and
contribution guidelines will be added as the application structure is
implemented.

## Project roadmap

-   [ ] Finalize requirements and application architecture
-   [ ] Set up the Flutter application
-   [ ] Set up the FastAPI backend
-   [ ] Design the reminder data model and PostgreSQL schema
-   [ ] Implement reminder CRUD operations
-   [ ] Integrate LangGraph for natural-language reminder management
-   [ ] Implement scheduling and notifications
-   [ ] Add voice input
-   [ ] Add tests, security controls, and deployment workflows
-   [ ] Explore conversational voice responses and personal-assistant
    features

## License

Creative Commons Legal Code

CC0 1.0 Universal

    CREATIVE COMMONS CORPORATION IS NOT A LAW FIRM AND DOES NOT PROVIDE
    LEGAL SERVICES. DISTRIBUTION OF THIS DOCUMENT DOES NOT CREATE AN
    ATTORNEY-CLIENT RELATIONSHIP. CREATIVE COMMONS PROVIDES THIS
    INFORMATION ON AN "AS-IS" BASIS. CREATIVE COMMONS MAKES NO WARRANTIES
    REGARDING THE USE OF THIS DOCUMENT OR THE INFORMATION OR WORKS
    PROVIDED HEREUNDER, AND DISCLAIMS LIABILITY FOR DAMAGES RESULTING FROM
    THE USE OF THIS DOCUMENT OR THE INFORMATION OR WORKS PROVIDED
    HEREUNDER.
