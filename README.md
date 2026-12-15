# UrbanRoute

Plan travel stops and keep an estimated trip budget in one place.

## Overview and existing setup

Local itinerary and estimated cost tracker with trip statuses and export. No live maps or routing.

## Run locally
Serve the repository with a static HTTP server, or open index.html for basic functionality. 

## Deploy on Vercel
Import this repository, select Other as the framework preset, leave build and install commands empty, and serve the repository root. No dependencies or environment variables are required.

## Scope
Browser-only prototype. No server, account system, shared database or cloud synchronization. Browser end-to-end tests and live deployment have not been performed.

## Technology stack

HTML, CSS, JavaScript and localStorage.

## System architecture

```mermaid
flowchart TD
    N0["Trip and itinerary form"] --> N1
    N1["Estimated cost records"] --> N2
    N2["Planned / Booked / Visited"] --> N3
    N3["Browser local storage"] --> N4
    N4["Trip summary and export"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Add a planned destination or activity"] --> N1
    N1["Enter estimated cost"] --> N2
    N2["Update booking and visited status"] --> N3
    N3["Review estimated trip spending"] --> N4
    N4["Export itinerary"]
```

## How to use

1. Add a planned destination or activity.
2. Enter estimated cost.
3. Update booking and visited status.
4. Review estimated trip spending.
5. Export itinerary.

## Project structure

```text
urbanroute/
├── README.md
└── index.html
```

## Suggested verification checklist

- [ ] Add sample destinations and costs.
- [ ] Check cost total and status changes.
- [ ] Refresh and inspect exported records.
- [ ] Treat costs as estimates; no routing engine is connected.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/urbanroute) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)
