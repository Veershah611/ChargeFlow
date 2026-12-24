# ChargeFlow

**EV Charging & Grid Load Manager**

Software Engineering Lab · 3CS511CC24 · Nirma University · Team of four

[Practical 1 (DOCX)](docs/labs/Lab_1_EV_Charging.docx) · [CMM report (DOCX)](docs/labs/CMM_EV_Charging.docx) · [System design](docs/design.md) · [Acceptance tests](tests/acceptance.md)

A station has a free charging bay. Does it have enough power for the next car?

At a **60 kW** station, two vehicles drawing **24 kW** each leave only **12 kW** available. A third driver can reserve a bay and request 20 kW, but the station can grant at most 12 kW. If another driver starts at the same instant, the two requests must share that remaining capacity.

ChargeFlow is our four-member Software Engineering lab project. We are designing a web application for a single simulated EV charging station. Drivers will be able to find a bay, join a queue and track session costs. Operators will manage power limits and tariffs, monitor live demand and investigate charger faults.

> **Project status**
>
> The lab reports, proposed design and a runnable power allocation experiment are available here. The web application, central API and WebSocket charger simulator are planned.

## What happens when two drivers start together?

The station must keep **total active charging power ≤ station capacity** at every step. If two requests both read 12 kW available before either records its allocation, each can claim the same 12 kW.

| Allocation method | Peak station load | Orders exceeding 60 kW |
| --- | ---: | ---: |
| Use the earlier reading | 72 kW | 4 of 6 |
| Recheck and allocate in one step | 60 kW | 0 of 6 |

The [experiment](simulation/capacity.py) enumerates every valid ordering of two reads and two commits for this example. The counts describe these six cases. They do not predict how often a real station would overload.

### Run the experiment

Use Python 3.9 or newer. The model and tests use only the standard library.

```sh
git clone https://github.com/Veershah611/ChargeFlow.git
cd ChargeFlow
python -m simulation.capacity
python -m unittest discover -s tests -v
```

The simulation prints all six event orders and their power totals. The test suite checks the outcomes and repeats the atomic allocation check for every initial whole-kW load from 0 to 60. On Windows, you can use `py` in place of `python`.

## Planned system

```mermaid
flowchart LR
    D[Driver] -->|Reserve or queue| UI[Web application]
    O[Operator] -->|Set limits and tariffs| UI
    UI <-->|Bookings and live status| API[Central API]
    S[Simulated chargers] -->|WebSocket heartbeats| API
    API -->|Power allocations| S
    API <-->|Sessions, readings and faults| DB[(Database)]
```

| Module | What it handles |
| --- | --- |
| Driver and operator access | Separate permissions for personal bookings and station settings |
| Live bay booking and queue | Bay availability, exclusive reservations and first-come, first-served queueing |
| Dynamic load and tariff control | Capacity checks, power allocation and time-based charges in INR per kWh |
| Energy and fault analytics | Energy delivered, fault history and downtime by bay and date |

The [design note](docs/design.md) describes the four bay states, an example heartbeat and how to calculate a session cost across a tariff change.

## Lab work

| Deliverable | Contents | Status |
| --- | --- | --- |
| [Practical 1 (DOCX)](docs/labs/Lab_1_EV_Charging.docx) | Problem statement, scope, objectives, stakeholders and 14 requirements | Documented |
| [Capability Maturity Model (DOCX)](docs/labs/CMM_EV_Charging.docx) | Process levels, review practices and the capacity experiment | Documented |
| [Acceptance test plan](tests/acceptance.md) | One scenario per requirement | Proposed |
| Practical 2 | Software Requirements Specification (SRS) | Next |

Later labs cover project scheduling, UML diagrams, formal specification in Z, implementation and testing.

## Repository guide

| Path | Purpose |
| --- | --- |
| [docs/labs/](docs/labs/) | Downloadable Word reports for Practical 1 and the Capability Maturity Model |
| [docs/design.md](docs/design.md) | Proposed station behaviour and data flow |
| [simulation/](simulation/) | Reproducible power allocation experiment |
| [tests/](tests/) | Automated model tests and planned application checks |

## Working as a team

Use [issues](https://github.com/Veershah611/ChargeFlow/issues) to describe work and [pull requests](https://github.com/Veershah611/ChargeFlow/pulls) to review changes. See [Contributing](CONTRIBUTING.md) for the proposed four-person workflow.
