# Brixie Sight — Product Direction & Design Principles

## Purpose

Brixie Sight is a modular system and network monitoring application designed to provide useful, understandable information about the computers, devices and services on our home network.

It should help answer practical questions, identify problems and provide visibility into the technology infrastructure without becoming an unnecessarily complicated monitoring platform.

Brixie Sight is a monitoring tool, not spyware. Respect for device owners and their privacy is a fundamental architectural requirement.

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
- Allow different dashboard layouts for different devices and display sizes.

Desktop monitors, laptops, tablets and small displays should all be supported.

Eventually, users should be able to customize their dashboard through simple controls and selectable layouts.

### Device Inspector

Provide a detailed inspection interface for individual devices.

Potential inspection panels include:

- Hardware.
- Performance.
- Storage.
- Network.
- Services.
- History.

Detailed information should be available when requested without overwhelming the main dashboard.

## 3. Modular architecture

Monitoring capabilities should be independent, reusable components.

New collectors, metrics, device types and services should be addable without redesigning the application.

The monitoring engine should remain independent of the dashboard.

Individual collectors should be independently configurable. CPU, memory, temperatures, storage and network information have different collection requirements and should not be forced into a single monitoring interval.

The monitoring system should support configurable profiles for individual devices.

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

## 6. Monitoring permissions and device ownership

Network presence does not imply permission for detailed monitoring.

Every device should have an individual monitoring profile that determines what information Brixie Sight is permitted to collect.

### Default monitoring

- Personal devices receive minimal monitoring by default.
- Network presence, availability and last-seen information can be maintained without inspecting personal activity.
- Infrastructure machines can receive more detailed monitoring according to their configured profiles.

### Owner-controlled monitoring

Device owners should control which monitoring capabilities are enabled on their own devices.

For example, an owner may choose:

- Network presence only.
- Selected hardware and performance metrics.
- Storage monitoring.
- Service monitoring.
- All available monitoring capabilities.
- No monitoring beyond basic network presence.

Users should be able to enable or disable individual capabilities without having to enable or disable everything.

### Enforced collection permissions

Monitoring permissions must be enforced by the collection system, not merely hidden in the dashboard.

If a device owner disables application monitoring, Brixie Sight must not collect application information in the background.

Disabled monitoring capabilities must not continue collecting data simply because their information is hidden from the user interface.

The device owner's permissions must be respected by the collectors themselves.

## 7. Adaptive monitoring frequency

Monitoring frequency should adapt to user activity, device importance and detected events.

Three primary operating states are proposed:

- **Idle:** Infrequent, lightweight checks.
- **Active:** Increased sampling when a device is selected for inspection.
- **Event:** Immediate follow-up when something important happens.

Individual collectors should have their own configurable sampling intervals.

For example, CPU utilization, hardware temperatures, storage health and network availability should not necessarily be collected at the same frequency.

Monitoring should increase when useful and decrease when it is not.

Avoid unnecessary background activity and excessive historical data collection.

## 8. Architecture and deployment

- Development: Windows 11 with WSL 2 and VS Code.
- Source control: GitHub.
- Primary deployment: G5 Ubuntu server.
- Application storage: Existing `/srv` SSD.
- Potential secondary monitoring node: Cubi mini-PC.
- Application technology: Python, FastAPI and modular collectors.
- Future integration: Brixie Assistant through reusable APIs.

## 9. Development philosophy

Build something useful early.

Prioritize working functionality over elaborate infrastructure and unnecessary complexity.

Start with device inventory, availability, hardware inspection and selected services.

Add capabilities when a genuine need arises.

Keep the architecture flexible enough to accommodate future features without requiring major redesigns.

**The objective is a useful, adaptable home-lab monitoring tool that grows with the network and its users—not an enterprise monitoring system.**

**Brixie Sight should provide visibility without sacrificing privacy, usefulness or control.**
