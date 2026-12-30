# Brixie Sight — Product Direction & Design Principles

## Purpose
Brixie Sight is a modular system and network monitoring application designed to provide useful, understandable information about the computers, devices and services on our home network.

It should help answer practical questions, identify problems and provide visibility into the technology infrastructure without becoming an unnecessarily complicated monitoring platform.

## 1. Useful information over excessive telemetry
Monitoring should serve a purpose.

Prioritize information that helps identify problems, understand hardware behavior or make informed decisions.

- Hardware temperatures and health.
- GPU utilization and AI activity.
- Device availability.
- Storage capacity and health.
- Selected network services.
- Network device presence, including guests and unfamiliar devices.

CPU, memory, network traffic and other metrics can be available when needed without requiring continuous historical collection.

Avoid accumulating large volumes of data that nobody uses.

## 2. A user-friendly interface
Brixie Sight should present information clearly rather than attempting to display everything simultaneously.

The interface should:

- Use readable text and meaningful visual indicators.
- Avoid overcrowded dashboards.
- Allow users to choose which information they see.
- Support configurable panels and expandable details.
- Adapt to different screen sizes and orientations.

Desktop monitors, laptops, tablets and small displays should all be supported.

Eventually, users should be able to customize their dashboard through simple controls and selectable layouts.

## 3. Modular architecture
Monitoring capabilities should be independent, reusable components.

New collectors, metrics, device types and services should be addable without redesigning the application.

The monitoring engine should remain independent of the dashboard.

## 4. Event-based notifications
Brixie Sight should identify interesting events and optionally notify the user.

Examples:

- AI applications starting or stopping.
- GPU activity or elevated temperatures.
- Devices joining or leaving the network.
- Important services becoming unavailable.
- Unexpected hardware or connectivity changes.

Notifications should be configurable and avoid unnecessary interruptions.

## 5. Practical security awareness
Security monitoring is welcome when it provides useful visibility.

Initial interests include:

- Identifying unfamiliar network devices.
- Detecting guest devices.
- Knowing which services are exposed.
- Highlighting meaningful security concerns.

Security features should be informative and nonintrusive.

Brixie Sight should not become an aggressive security appliance that interferes with normal network operation.

## 6. Architecture and deployment

- Development: Windows 11 with WSL 2 and VS Code.
- Source control: GitHub.
- Primary deployment: G5 Ubuntu server.
- Application storage: Existing `/srv` SSD.
- Potential secondary monitoring node: Cubi mini-PC.
- Application technology: Python, FastAPI and modular collectors.
- Future integration: Brixie Assistant through reusable APIs.

## 7. Development philosophy
Build something useful early.

Prioritize working functionality over elaborate infrastructure and unnecessary complexity.

Start with device inventory, availability, hardware inspection and selected services.

Add capabilities when a genuine need arises.

**The objective is a useful, adaptable home-lab monitoring tool that grows with the network and its users—not an enterprise monitoring system.**
