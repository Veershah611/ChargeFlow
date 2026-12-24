# Acceptance test plan

[Initial requirements](../docs/labs/01-project-scope.md#requirements) · [System design](../docs/design.md)

These scenarios are proposed for the application. Only the separate [capacity model tests](test_capacity.py) are automated at this stage.

Use a simulated 60 kW station, two driver accounts and an operator. Reset the fixture between cases. Record the build, steps, expected outcome, actual outcome and supporting event log for each run.

| Requirement | Scenario | Expected result |
| --- | --- | --- |
| R1 | Sign in once as a driver and once as an operator. | Each account opens its role-specific dashboard. |
| R2 | Replay idle, reservation, charging and fault events. | The bay displays exactly one corresponding state after each event. |
| R3 | Send simultaneous reservations for one idle bay, then cancel the accepted reservation. | Only one succeeds. Cancellation releases the bay. |
| R4 | Queue A and then B while every bay is occupied. Release one bay. | A gets the first offer and B advances to first in line. |
| R5 | Submit the [sample heartbeat](../docs/design.md#example-heartbeat). | The database retains the bay, timestamp, state, kW and kWh values. |
| R6 | Set both tariffs, then try to reduce capacity to 45 kW while 48 kW is allocated. | Rates are saved. The invalid capacity change is rejected. |
| R7 | Charge 5 kWh at ₹8/kWh and 2.5 kWh at ₹12/kWh. | The running cost advances from ₹40 to ₹70. |
| R8 | With 48 kW committed, submit two simultaneous 20 kW requests. | Combined new grants are at most 12 kW. Total load never exceeds 60 kW. |
| R9 | Inject a fault while charging. Attempt another booking before and after operator recovery. | Power stops and the fault is logged. Booking resumes only after recovery. |
| R10 | Filter by bay and date with a known 7.5 kWh session and one 10-minute fault. | Report shows 7.5 kWh, one fault and 10 minutes of downtime, excluding other bays and dates. |
| R11 | Time the interval from API receipt to the new state appearing on the dashboard. | Each accepted update appears within two seconds. |
| R12 | As driver A, try to cancel B's reservation and change the tariff. | Both actions are denied and the original records remain unchanged. |
| R13 | On a phone browser, reserve a bay and then check queue position in a separate full-station scenario. | Both actions are available and the results are readable. |
| R14 | Send a fault event followed by an older charging heartbeat for the same bay. | The current state remains Faulted. |
