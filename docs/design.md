# ChargeFlow system design

[Project overview](../README.md) · [Requirements](labs/01-project-scope.md#requirements) · [Acceptance scenarios](../tests/acceptance.md)

This proposal covers one simulated station. The browser displays availability and sends user actions to a central API. The API checks permissions, allocates power and persists reservations, readings, sessions and faults. The simulator supplies charger events over WebSockets.

## Bay lifecycle

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Reserved: Driver books bay
    Reserved --> Idle: Driver cancels
    Reserved --> Charging: Session starts with power
    Charging --> Idle: Session ends
    Idle --> Faulted: Fault reported
    Reserved --> Faulted: Fault reported
    Charging --> Faulted: Stop power on fault
    Faulted --> Idle: Operator confirms recovery
```

A waiting driver has a queue entry. A reservation belongs to one driver and holds one bay. If there is no idle bay, offer the next free bay to the first driver in line. A reserved bay can wait at zero power while other sessions use the station's full capacity.

## Allocation rule

For a new session, grant the smaller of the requested power and the remaining station capacity. Check available power and record the grant in one atomic operation. Include allocations already committed even when the next heartbeat has yet to arrive.

- **Start** — grant up to the available limit. Keep the bay reserved if the grant is zero.
- **Stop or fault** — stop charging, record the final reading and release the allocation. Block new reservations on a faulted bay until recovery.
- **Change capacity** — reject an operator setting below the total committed load.

The [two-request model](../simulation/capacity.py) demonstrates why stale readings can cause over-allocation. Real database concurrency and WebSocket delivery remain implementation work.

## Example heartbeat

```json
{
  "bayId": "B03",
  "timestamp": "2026-01-17T10:30:00Z",
  "state": "Charging",
  "powerKw": 12,
  "energyKwh": 7.5
}
```

The proposed payload uses power in kW and cumulative session energy in kWh. Record the event for analysis. Only a newer reading can advance a bay's live view. Measure the two-second dashboard target from API receipt to display.

## Tariff example

Use the energy consumed in each tariff interval. For a session that crosses a rate change, split the readings at the boundary and add the interval costs.

| Interval | Energy | Example rate | Cost |
| --- | ---: | ---: | ---: |
| Off-peak | 5 kWh | ₹8/kWh | ₹40 |
| Peak | 2.5 kWh | ₹12/kWh | ₹30 |
| **Session** | **7.5 kWh** | | **₹70** |

These are sample rates for testing. Payment processing, physical charger control and utility grid dispatch are outside the prototype.
