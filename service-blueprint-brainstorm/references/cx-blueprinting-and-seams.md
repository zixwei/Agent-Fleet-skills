# CX-First Service Blueprinting & Seam Engineering Reference

Operational rules for translating outside-in discovery into a seam-free service blueprint where people, props, frontstage/backstage processes, and waiting states serve customer ease and memorable peaks.

## 1. People, Props, and Processes Connected to Touchpoints (NN/g)
A service blueprint visualizes relationships among:
- **People** (frontstage staff, backstage specialists, support teams)
- **Props** (physical or digital evidence the customer perceives + internal tools in inventory)
- **Processes** (frontstage, backstage, and support workflows)

Every backstage step and inventory item should trace up to a visible customer goal and touchpoint, because unlinked backstage work adds internal cost and handoff lag without improving customer outcomes.

## 2. Hide Back-End System Splits Behind One Quick Access Path (GOV.UK)
Users do not need or want to know that saved information sits across multiple back-end databases or departments; they just need **one quick access path**. Whenever two internal teams or tools must coordinate (`frontstageSteps` / `backstageSteps` / `support`), absorb the complexity below the Line of Visibility so the customer never repeats information or switches channels.

## 3. Engineer Waits & Interactive Response Limits (Maister & NN/g)
Apply waiting psychology directly inside `waitDesign` and stage flows:
- **Acknowledge Pre-Process Arrival:** Anxiety is much higher waiting *to be served* than while being served (`fear of being forgotten`). Always include immediate acknowledgment (`<= 10s` digital receipt or instant host greeting).
- **Occupy Waiting Time:** Give waiting customers useful, effortless occupation (`occupiedStrategy`) rather than idle queues.
- **Explain Delays & Show ETAs (`> 10s`):** Interactive software thresholds: `0.1s` instantaneous, `1.0s` uninterrupted flow, `> 10s` mandatory progress/expected-completion feedback (`completionFeedback`). Clear delay explanations eliminate powerlessness.

## 4. Internal Weak Links & Closed-Loop To-Be Redesign
Complex experiences break due to internal organizational weak links when departments optimize only their own isolated touchpoint. Always close the loop: every bottleneck or `failPoint` diagnosed in discovery must produce concrete upgrades inside the To-Be stage (`frontstageSteps`, `backstageSteps`, `support`, `inventoryMapping`) AND an immediate frontline `recoveryPlaybook`.
