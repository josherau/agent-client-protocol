# ABC-lite and time-driven ABC: working method

Contents: when to use, pool and driver menu, rate build, TDABC time equations, data-quality grading, common pitfalls.

## 1. When ABC-lite is enough

Use ABC-lite (4-6 pools, drivers from existing systems) when total cost-to-serve is under about 25% of revenue and the client has no activity-tracking system. Use full TDABC when a single department (customer service, warehouse) is more than 8% of revenue and staff time varies by activity.

## 2. Pool and driver menu

| Pool | Typical cost lines | Driver (choose one) | Source |
|---|---|---|---|
| Order entry and processing | Order desk salaries, EDI fees | Order lines | ERP |
| Warehouse pick/pack/ship | Warehouse labor, supplies | Lines picked or cartons | WMS/ERP |
| Delivery | Fleet, drivers, outbound freight not billed | Deliveries or stops (miles for long-haul) | TMS/ERP |
| Customer service and support | Support staff, tools | Tickets or handle minutes | Help desk |
| Returns and credits | Returns labor, restock, scrap | Return events | ERP |
| Collections and billing | AR staff, collection agency | Invoices and collection touches | AR system |
| Account management and onboarding | AM salaries, implementation | Hours logged or accounts by tier | CRM/PSA |

## 3. Rate build

Pool rate = annual pool cost ÷ total annual driver units. Pool cost comes from GL by department, with payroll taxes and benefits included. Idle capacity stays in a separate "unused" line rather than being spread across customers.

## 4. TDABC time equations

Capacity cost rate = department cost ÷ practical capacity minutes (FTE × available hours × 60 × 80-85% `[Est]`).
Example equation, order handling: 3 min per order line + 25 min per special-handling event + 15 min per return. Calibrate by observation or interviews; re-run when process changes.

## 5. Data-quality grade (report with the result)

| Grade | Condition | Label |
|---|---|---|
| A | Drivers measured in systems for ≥ 90% of cost pools | Report as `[Calc]` |
| B | 60-90% measured; rest from interviews | `[Calc]` with the interview pools tagged `[Est]` |
| C | < 60% measured | All CTS figures `[Est]`; directional only |

## 6. Pitfalls

Allocating shared production or purchasing to customers that do not drive it; double-counting freight already in COGS; ignoring that bonus and commission plans are variable costs of the customer; applying last year's rates after a process or headcount change; using revenue as a driver.
