# CX Behavioral Laws (Research-Grounded)

Empirical behavioral laws and actionable CX design rules synthesized from NN/g, Laws of UX, CEB / Qualtrics (*The Effortless Experience*), David Maister, IxDF, GOV.UK Service Manual, and PMC online service recovery research.

---

## 1. Peak-End Rule vs. Customer Effort (CES) — How They Work Together

| Law / Evidence | Core Empirical Finding | Design Rule for CX Architects |
|---|---|---|
| **Peak-End Rule** (NN/g, Laws of UX) | Customers judge and remember experiences largely by their **most intense positive or negative moments (peaks)** and **how the experience ends**, rather than averaging every moment equally. | Design **1–2 intentional Signature Peaks** (`signature-peak`) plus a warm, effortless **Positive Ending** (`positive-ending`). Protect against sharp negative troughs anywhere in the flow. |
| **Customer Effort Score (CEB / Qualtrics)** | Reducing customer effort to solve a problem is a stronger predictor of loyalty than delight; removing obstacles lowers service costs and attrition. **96%** of high-effort interactions produce increased disloyalty vs. **9%** for low-effort ones. | Make every other stage a frictionless **Hygiene Stage** (`hygiene`). Eliminate repeated info, channel switches, generic scripts, and agent transfers. |

> **Resolution Rule:** Never trade away low effort in routine or recovery steps in favor of theatrical "delight." First make hygiene & recovery effortless; then concentrate signature memorable moments into 1–2 high-leverage stages and the ending.

---

## 2. Psychology of Waiting & Interactive Response Limits

From David Maister (*The Psychology of Waiting Lines*) and Jakob Nielsen (*Response Times: The 3 Important Limits*):

1. **Waiting to Be Served > Waiting While Being Served:** Customer anxiety is much higher before service begins ("am I forgotten?") than during active service.
   - *Design Rule:* Acknowledge arrival immediately (name check, digital queue badge, greeting within seconds).
2. **Occupied Time Feels Shorter Than Unoccupied Time:** Idle waiting stretches perceived duration.
   - *Design Rule:* Give waiting customers purposeful occupation (pre-browse menu, live prep view, onboarding quick-win).
3. **Unexplained Waits Amplify Uncertainty & Powerlessness:** Lack of explanation breeds frustration and rudeness toward frontline staff.
   - *Design Rule:* State why a delay happens and show honest progress/ETA.
4. **Interactive UI Response Thresholds:**
   - `<= 0.1s`: feels instantaneous (show result directly).
   - `<= 1.0s`: keeps user flow of thought uninterrupted.
   - `> 10.0s`: loses focused user attention -> **mandatory completion-time feedback / ETA indicator**.

---

## 3. Hidden Organizational Seams & Back-End Silos

From NN/g (*Service Design 101*, *Service Blueprints*) & GOV.UK (*Service Manual*):

- Complex experiences fail due to internal weak links and departments measured only on the single touchpoint they own.
- Users neither know nor care that data sits across 2+ separate back-end systems—they need **one quick access path** with complexity hidden below the Line of Visibility.
- Always design `backstageSteps` + `support` so customers never act as human middleware bridging disconnected internal tools.

---

## 4. Service Recovery Paradox, Online Failures & Core Metrics

From PMC (*Online Service Recovery Stages & Loyalty*) & GOV.UK (*Measuring Success*):

- **Service Recovery Paradox (SRP):** High recovery performance can lift post-recovery satisfaction *above* pre-failure satisfaction, whereas flawed recovery triggers a **double negative effect**.
- **Online Failure Risk & Review Exposure:** Online failures occur more frequently than offline ones, and consumers readily post public reviews on review platforms. Timely **response speed** and **compensation** during early recovery stages positively drive consumer loyalty via relationship quality.
- **4 Core Service KPIs (GOV.UK) + CX Outcomes:**
  - Always track **Cost per Transaction**, **User Satisfaction (CSAT)**, **Completion Rate**, and **Digital Take-up** (where multi-channel applies), alongside **CES**, **NPS**, and **Churn Rate**.
  - Use **stage-level completion rate drop-offs** to pinpoint exactly where to aim follow-up user research ("why did users exit here?").
