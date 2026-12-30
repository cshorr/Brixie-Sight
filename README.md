# Brixie Sight

**Know what's running. Understand what's happening.**

Brixie Sight is a system monitoring and visualization application designed to bring an entire digital environment into view.

The goal is simple: provide a useful overview of connected computers, networks, servers, and services, with the ability to investigate individual systems when more detail is needed.

## The Vision

Brixie Sight is designed around two levels of visibility.

### Overview

A quick glance at the entire environment:

- Computer health and performance.
- CPU, GPU, memory, and storage.
- Network connectivity and activity.
- Server and service availability.
- Important system alerts.

### Inspection

A deeper look when something needs attention:

- Individual computer statistics.
- Network and connectivity diagnostics.
- Server health and storage.
- Service and container status.
- Historical performance information.

The dashboard should be informative without becoming cluttered. Important information should be immediately visible, with additional detail available when requested.

## Relationship to Brixie

Brixie Sight is the first independent application in the larger Brixie ecosystem.

It must be useful as a standalone product while establishing reusable interfaces and services that may eventually integrate with Brixie Assistant.

See the [Brixie parent project](https://github.com/YOUR_USERNAME/Brixie) for the overall vision and product family.

## Development Goals

1. Establish a reliable monitoring foundation.
2. Collect information from Windows and Linux systems.
3. Monitor network devices and infrastructure services.
4. Develop a clean, responsive dashboard.
5. Provide detailed inspection and diagnostic capabilities.
6. Introduce historical monitoring and visualization.
7. Design reusable APIs for future Brixie integration.
8. Package and deploy the application using Docker.

## Technology Roadmap

The initial development environment will explore:

- **WSL 2 / Ubuntu:** Linux development environment.
- **Python:** Backend development and data collection.
- **FastAPI:** Application APIs.
- **HTML, CSS and JavaScript:** Dashboard interface.
- **Git / GitHub:** Source control and project management.
- **Docker:** Packaging and deployment.
- **Monitoring integrations:** System metrics, network statistics and service health.

Technology choices may evolve as the project develops.

## Development Principles

- Build incrementally and test frequently.
- Prefer practical functionality over unnecessary features.
- Keep the application modular and maintainable.
- Avoid exposing credentials or private infrastructure information.
- Document configuration and architectural decisions.
- Maintain compatibility with the larger Brixie ecosystem.
- Never sacrifice reliability for visual appearance.

## Learning Through Development

Brixie Sight is also our practical environment for learning modern IT and software development.

The project will provide hands-on experience with Linux administration, Windows interoperability, networking, Python, APIs, Docker, GPU computing, and application deployment.

Each learning milestone should contribute something tangible to the application.

## Project Status

**Phase 1 — Foundation and planning.**

Initial objectives:

- [ ] Establish repository and documentation.
- [ ] Inspect and configure the WSL 2 development environment.
- [ ] Define the monitoring architecture.
- [ ] Build the initial application prototype.
- [ ] Establish the first monitoring integrations.

---

*Brixie Sight — The first building block of a larger ecosystem.*
