# Capability Maturity Model for ChargeFlow

[ChargeFlow](../../README.md) · Software Engineering Lab · 3CS511CC24 · Team of four

## Aim

To show how a four-member team can improve the way it designs, tests and reviews ChargeFlow, using the station power limit as a running example.

## Why process maturity matters

An idle bay can accept a reservation even when the station has no power left to allocate. If two requests claim the same remaining power, their combined load can exceed the limit.

The Capability Maturity Model describes how consistently a team performs its work. For ChargeFlow, the key question is whether every change to booking or charging preserves the station limit.

## What each level means for ChargeFlow

Level 0 describes a missing or incomplete practice. Each higher level builds on the previous one.

| Level | How the team works | Why it matters for ChargeFlow |
| --- | --- | --- |
| 0. Incomplete | The team has no check for two drivers starting at once. | Both drivers could claim the same available power. |
| 1. Performed / Initial | One developer checks a start by hand without recording the steps. | A single request may pass while a timing error goes unnoticed. |
| 2. Managed / Repeatable | A tester owns a written plan, records results and tracks fixes. | A teammate can reproduce a capacity failure and verify the fix. |
| 3. Defined | All modules use the same event format and review checklist. | A fault stops charging, blocks the bay and appears in the same log. |
| 4. Quantitatively Managed | The team tracks overloads and update delays across builds. | One overload or an update over two seconds flags a failed check. |
| 5. Optimized | The team studies missed defects and tests changes to its review process. | Adding simultaneous starts to every review can catch regressions earlier. |

## Process areas and team practices

Our four modules share a review process. Each module has a goal, a check the team can repeat and a record that a teammate can inspect.

### Level 2. Manage the work

Link each of the 14 requirements to a task, an owner and an acceptance test. Give each member access to the simulator, test database and version history. Ask a driver and an operator to review the expected behaviour before implementation.

| Module | Specific goal | Practice and evidence |
| --- | --- | --- |
| Authentication | Drivers can manage their own bookings. Only operators can change station settings. | Test both roles against each action. Save the access matrix and failed attempts. |
| Bay booking and queue | A bay has only one reservation. Waiting drivers receive free bays in order. | Submit two bookings for the same bay. Record the accepted request and queue order. |
| Load and tariffs | Keep total power within capacity and charge each interval at the correct rate. | Replay simultaneous starts and a tariff change. Compare allocations and costs with hand calculations. |
| Energy and faults | Keep live status current and report energy use and downtime accurately. | Replay a fault and a delayed heartbeat. Check the event log, dashboard and report against the input. |

At each lab review, compare planned and completed tasks, record open defects and keep the reviewed code, test data and results under the same version tag.

### Level 3. Define a common process

Use one approved sequence for every change. Confirm the requirement, update the design, implement the change, obtain a peer review and rerun the affected tests. Train each member to replay the same charger events from a clean database.

For a fault during charging, the controller stops power, the booking module blocks the bay and the analytics module records the interruption. Reviewers should verify all three outcomes against the same event ID before accepting the change.

### Levels 4 and 5. Measure and improve

Track how many defects reach integration testing after peer review. If reviewers miss concurrent starts, add the six orders in the experiment below to the checklist. Compare the next builds to see whether fewer defects escape review.

## Worked example of quantitative control

Two bays each draw 24 kW at a 60 kW station. That leaves 12 kW available. Suppose two more drivers, A and B, each request 20 kW before the next charger update arrives.

### What happens if both requests read the same value?

A small simulation separated each request into two steps, reading the available power and committing an allocation. Each read must come before its own commit. This gives six possible orders. An atomic allocation rechecks capacity and records the grant in one indivisible step.

| Order of events | Use the earlier reading | Atomic allocation |
| --- | --- | --- |
| One request finishes before the other reads (2 orders) | The first receives 12 kW. The second receives 0 kW. Total load is 60 kW. | The total stays at 60 kW in both orders. |
| Both requests read before either commits (4 orders) | Each sees 12 kW available and claims it. Total load reaches 72 kW. | The first receives 12 kW. The second waits. Total load is 60 kW. |
| Capacity violations | 4 of 6 orders (66.7%) | 0 of 6 orders (0%) |

These counts describe the six orders in a simplified model. They do not estimate the probability of failure at a station or establish that the application has passed testing.

[Run the simulation](../../README.md#run-the-experiment) or [review its tests](../../tests/test_capacity.py).

### Proposed checks for each build

| Measure | How to calculate it | Decision |
| --- | --- | --- |
| Capacity violations | Count cases where total active power exceeds capacity at any step. | Reject the build if any case exceeds the limit. |
| Dashboard delay | Measure elapsed time from heartbeat receipt to display of the new state. | Investigate any update that takes over 2 seconds. |
| Review coverage | Divide reviewed changes by all changes submitted for the build, then multiply by 100. | Require peer review of every change before merging. |

### Conclusion

Level 2 is our proposed first target. Each module needs an owner, a repeatable check and a record of its results. The six request orders give us a starting point for load control. We need evidence from repeated reviews and builds before assessing the team’s maturity.
