# Practical 1 · Project scope and requirements

[ChargeFlow](../../README.md) · Software Engineering Lab · 3CS511CC24 · Team of four

## Aim

To identify the project scope, objectives, problem statement and requirements for the EV Charging & Grid Load Manager.

## Project scope

The proposed web application manages one simulated electric vehicle (EV) charging station. Drivers can reserve a bay, join a queue and track their charging costs. Operators can set the station’s power limit and tariffs, monitor demand and review faults.

Simulated chargers send periodic status updates (heartbeats) over WebSockets to a central API. The API stores each reading in a database and coordinates bookings and power allocation.

| In scope | Out of scope |
| --- | --- |
| Driver and operator sign-in | Vehicle registration checks |
| Live bay status and reservations | Bookings across multiple stations |
| First-come, first-served queue | Route planning and navigation |
| Power allocation within the station limit | Control of the utility grid |
| Time-based tariffs and session costs | Online payments and refunds |
| Simulated charger heartbeats | Physical charger connections |
| Energy, fault and downtime reports | Hardware repairs |

## Objectives

1. Give drivers and station operators separate access to the functions they need.
2. Show drivers which bays are idle, reserved, charging or faulted.
3. Prevent double bookings and offer free bays to waiting drivers in order of arrival.
4. Keep the combined charging power of all bays within the station’s capacity.
5. Show drivers how peak and off-peak rates affect the cost of a session.
6. Stop charging at a faulty bay and block reservations until it returns to service.
7. Help operators compare energy use, fault counts and downtime across bays.

## Problem statement

A driver sees an empty bay at a 60 kW station and requests 20 kW. Two other vehicles are already drawing 24 kW each. Granting the full request would raise the total load to 68 kW, which exceeds the station limit by 8 kW.

Bay availability alone cannot tell a driver when charging can begin or how much power is available. Two drivers could also try to reserve the same bay at once. If a charger fails, the operator needs to know which session stopped and how much energy the vehicle received before the fault.

The system checks both bay status and available power. In this example, it can assign the third vehicle up to 12 kW. If all 60 kW are in use, the bay stays reserved until power becomes available. The controller counts each allocation immediately so that a second request cannot claim the same power before the next heartbeat arrives.

## Requirement identification

### Stakeholders

| Stakeholder | Uses the system | Main need |
| --- | --- | --- |
| EV driver | Yes | Reserve a bay, check queue position and track charging costs |
| Station operator | Yes | Set power limits and tariffs, monitor active sessions and respond to charger faults |
| Station owner | Receives reports | Compare energy use and downtime across bays to identify unreliable chargers |
| Maintenance team | Receives fault logs | Find recurring faults and check when each affected bay returned to service |
| Billing team | Receives session records | Check energy use and the rate applied to each session |
| Grid operator | No | Keep station demand within the agreed power limit |

### Elicitation techniques

| Technique | With | Purpose |
| --- | --- | --- |
| Planned interview | Station operator | Clarify how to handle competing requests and bays that lose power |
| Planned interview | Maintenance team | Identify the fault details needed before a bay can reopen |
| Proposed survey | EV drivers | Find out what drivers need to see while waiting for a bay |
| Planned observation | Two drivers and a simulated station | Trace simultaneous bookings and check the load at each step |
| Planned review | Sample tariff schedule | Check how to calculate the cost of a session that spans two tariff periods |

### Requirements

| ID | Requirement | Type | Stakeholder |
| --- | --- | --- | --- |
| R1 | Drivers and operators sign in to separate dashboards | Functional | Driver, operator |
| R2 | Each bay shows one live state: Idle, Reserved, Charging or Faulted | Functional | Driver, operator |
| R3 | Drivers can reserve or release a bay. The system rejects a second booking for the same bay | Functional | Driver |
| R4 | Drivers see their queue position. The first in line gets the next idle bay | Functional | Driver |
| R5 | The API stores each heartbeat’s bay ID, time, state, power (kW) and energy (kWh) | Functional | Operator |
| R6 | Operators set peak and off-peak rates in INR per kWh and cannot lower the station limit below the power already allocated | Functional | Operator |
| R7 | Drivers see the running cost as the sum of each period’s energy use multiplied by its rate | Functional | Driver, billing team |
| R8 | Total active power across all bays must never exceed station capacity, even during simultaneous starts | Business rule | Operator, grid operator |
| R9 | A fault stops charging, logs the event and blocks the bay until the operator confirms recovery | Functional | Operator, maintenance team |
| R10 | Operators can filter energy use, fault counts and downtime by bay and date range | Functional | Owner, operator |
| R11 | The dashboard shows each new bay state within 2 seconds of receiving its heartbeat | Non-functional (performance) | Driver, operator |
| R12 | Drivers can manage only their own bookings. Only operators can change station settings | Non-functional (security) | All |
| R13 | Drivers can reserve a bay and check their queue position in a phone browser | Non-functional (usability) | Driver |
| R14 | An older heartbeat cannot overwrite a more recent bay status | Non-functional (reliability) | Operator |

## Conclusion

We defined the project scope, seven objectives and the problem statement. We identified six stakeholder groups and 14 initial requirements for the Software Requirements Specification (SRS) in Practical 2.

[View the acceptance scenarios for these requirements](../../tests/acceptance.md)
