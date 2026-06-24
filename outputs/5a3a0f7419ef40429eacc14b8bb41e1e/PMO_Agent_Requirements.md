## Page 1

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
PMO AI AGENT
Requirements & Specifications
AI Arena — Team Challenge 2026 | MATC Allianz
Document PMO AI Agent — Requirements & Specifications
Version 1.0
Date June 2026
Project AI Arena — Team Challenge
Team MATC Allianz — Data & AI
Classification MANDATORY DELIVERABLE
Confidential — AI Arena Competition 2026 Page 1 of 10

|  |  |  |
| --- | --- | --- |
|  | PMO AI AGENT |  |
|  | Requirements & Specifications |  |
|  | AI Arena — Team Challenge 2026 | MATC Allianz |  |
|  |  |  |

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Document |  |  | PMO AI Agent — Requirements & Specifications |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Version |  |  | 1.0 |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Date |  |  | June 2026 |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Project |  |  | AI Arena — Team Challenge |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Team |  |  | MATC Allianz — Data & AI |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Classification |  |  | MANDATORY DELIVERABLE |  |
|  |  |  |  |  |  |

## Page 2

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
1. Executive Summary
The PMO AI Agent is the mandatory deliverable of the AI Arena Team Challenge 2026.
Each competing team must design, build, and demonstrate an intelligent agent that
automates one or more repetitive PMO (Project Management Office) operational tasks
currently performed manually by the MATC Allianz team.
The agent must reduce manual effort, improve data accuracy, and operate reliably across
the three core PMO workflows identified below. This document defines the functional
requirements, technical specifications, acceptance criteria, and evaluation framework that all
teams must follow.
3 Core Workflows 4 Weeks 200 Points
to automate to build & deliver available from checkpoints
2. Background & Context
The MATC Allianz PMO team currently performs several time-consuming operational tasks
manually on a recurring basis. These tasks involve cross-referencing multiple data sources,
sending communications, tracking responses, and maintaining up-to-date records across
various files and systems.
Three key processes have been identified as candidates for AI-driven automation:
• Validation MyTE — bi-monthly timesheet validation across multiple trackers
• Validation SLA 1 — monthly SLA comparison between capacity and actuals
• Client Satisfaction Survey + Follow-up — survey dispatch and response tracking
Teams are expected to analyse these workflows, identify the most impactful automation
opportunities, and deliver a working AI agent that demonstrably reduces the manual effort
required.
3. PMO Workflows — Functional Requirements
The following three workflows constitute the core scope of the PMO AI Agent. Each workflow
description includes the current manual process, the required automation behaviour, inputs,
outputs, and acceptance criteria.
3.1 Validation MyTE
Frequency Every 2 weeks
Confidential — AI Arena Competition 2026 Page 2 of 10

|  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 3 Core Workflows |  |  | 4 Weeks |  |  | 200 Points |  |
|  | to automate |  |  | to build & deliver |  |  | available from checkpoints |  |
|  |  |  |  |  |  |  |  |  |

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Frequency |  |  | Every 2 weeks |  |
|  |  |  |  |  |  |

## Page 3

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
Est. Manual 2 JH (person-hours) per cycle
Duration
Priority HIGH
3.1.1 Current Manual Process
Every two weeks, the PMO team manually performs the following steps:
1. Open and review the Leaves Tracker, “Astreintes/Intervention” File, Overtime Tracker,
Training Tracker and Shift Planning files.
2. Cross-reference entries against MyTE timesheet submissions to identify
discrepancies.
3. Highlight and log all discrepancies found.
4. Send reminder/correction request communications to people with discrepancies.
5. Confirm that everyone has recorded their leaves on the Leaves Tracker when asked.
6. Update the Leaves Tracker once validation is complete.
3.1.2 Required Agent Behaviour
The PMO AI Agent must automate or assist with the following:
• Automatically read and consolidate data from all source files (Leaves Tracker,
Astreintes/Intervention File, Overtime Tracker, Training Tracker, Shift Planning).
• Compare consolidated data against MyTE submissions and identify all discrepancies.
• Generate a structured discrepancy report highlighting who are having issues and the
nature of each discrepancy.
• Draft and send reminder communications to affected persons.
• Track corrections required from the affected persons
• Provide a summary dashboard of the validation run (number of agents checked,
discrepancies found, resolved, pending).
3.1.3 Acceptance Criteria
• Agent correctly identifies ≥ 95% of discrepancies when tested against a known
dataset.
• Reminder communications are drafted accurately with the correct person and
discrepancy details.
• Full validation cycle completes in < 4 hours (vs. 2 man-days manually).
3.2 Validation SLA 1
Frequency Monthly
Est. Manual 1.5 JH (person-hours) per cycle
Duration
Confidential — AI Arena Competition 2026 Page 3 of 10

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Est. Manual |  | 2 JH (person-hours) per cycle |  |  |
|  | Duration |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Priority |  |  | HIGH |  |
|  |  |  |  |  |  |

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Frequency |  |  | Monthly |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Est. Manual |  | 1.5 JH (person-hours) per cycle |  |  |
|  | Duration |  |  |  |  |
|  |  |  |  |  |  |

## Page 4

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
Priority HIGH
3.2.1 Current Manual Process
Every month, the PMO team manually performs the following steps:
7. Extract capacity data from the Capacitaire file.
8. Extract actual timesheet data from MyTE.
9. Manually compare the two datasets to identify SLA variances.
10. Build or update a dashboard with the comparison figures.
11. Ensure all figures are pre-calculated and ready for stakeholder review.
3.2.2 Required Agent Behaviour
The PMO AI Agent must automate or assist with the following:
• Automatically ingest data from both the Capacitaire file and MyTE exports.
• Perform the day-count comparison between capacity and actuals for all relevant
resources.
• Calculate SLA variances and flag any thresholds exceeded.
• Populate a dashboard directly with the comparison figures — pre-calculated and ready
for review.
• Generate a monthly SLA report with trend analysis (if historical data is available).
3.2.3 Acceptance Criteria
• Dashboard is populated automatically without manual data entry.
• All figures match manual calculation within ± 0 (exact match required for financial
data).
• Variance flags are triggered correctly when SLA thresholds are exceeded.
• Monthly report is generated and ready in < 5 minutes.
3.3 Client Satisfaction Survey + Follow-up
Frequency On demand — based on squad movements
Est. Manual Variable — high effort per cycle
Duration
Priority MEDIUM–HIGH
3.3.1 Current Manual Process
Every two months, the PMO team manually performs the following steps:
Confidential — AI Arena Competition 2026 Page 4 of 10

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Priority |  |  | HIGH |  |
|  |  |  |  |  |  |

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Frequency |  |  | On demand — based on squad movements |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Est. Manual |  | Variable — high effort per cycle |  |  |
|  | Duration |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Priority |  |  | MEDIUM–HIGH |  |
|  |  |  |  |  |  |

## Page 5

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
12. Identify relevant resources based on squad movements.
13. Send evaluation files on Week 4 to identified contacts.
14. If no feedback received after 3 days → send first reminder.
15. If no feedback received after 5 days from original send → send second reminder.
16. At Month 4, send a second evaluation to the same contacts.
17. Apply the same 3-day and 5-day reminder cadence for the Month 4 evaluation.
18. Continue follow-ups until feedback is received.
19. Update the tracking file with evaluation rankings received for both Week 4 and Month
4 evaluations.
3.3.2 Required Agent Behaviour
The PMO AI Agent must automate or assist with the following:
• Monitor squad movement data and automatically trigger the survey workflow when a
movement is detected.
• Dispatch Week 4 evaluation files to the correct contacts automatically.
• Track response status per contact and per evaluation cycle.
• Automatically send reminder emails at the defined intervals (Day +3, Day +5) if no
response is received.
• Trigger the Month 4 evaluation dispatch automatically.
• Apply the same reminder logic to the Month 4 evaluation.
• Continue follow-up cadence until a response is received or a maximum retry limit is
reached.
• Update the tracking file automatically with received rankings for W4 and M4
evaluations.
• Provide a status dashboard showing: evaluations sent, pending, received, and
overdue.
3.3.3 Follow-up Timeline
Trigger
Action Description
Point
Week 4 Initial send Send evaluation file to relevant contacts based on
squad movement.
W4 + 3 Reminder #1 Send first reminder to contacts who have not yet
days responded.
W4 + 5 Reminder #2 Send second reminder. Continue follow-up until
days response received.
Month 4 Second Send Month 4 evaluation to the same contacts.
evaluation
M4 + 3 Reminder #1 First reminder for Month 4 evaluation.
days
Confidential — AI Arena Competition 2026 Page 5 of 10

|  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Trigger |  | Action |  |  | Description |  |  |
|  | Point |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| Week 4 |  |  | Initial send |  |  |  | Send evaluation file to relevant contacts based on |  |
|  |  |  |  |  |  |  | squad movement. |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  | W4 + 3 |  | Reminder #1 |  |  |  | Send first reminder to contacts who have not yet |  |
|  | days |  |  |  |  |  | responded. |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  | W4 + 5 |  | Reminder #2 |  |  |  | Send second reminder. Continue follow-up until |  |
|  | days |  |  |  |  |  | response received. |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
| Month 4 |  |  |  | Second |  | Send Month 4 evaluation to the same contacts. |  |  |
|  |  |  |  | evaluation |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  | M4 + 3 |  | Reminder #1 |  |  | First reminder for Month 4 evaluation. |  |  |
|  | days |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

## Page 6

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
M4 + 5 Reminder #2 Second reminder. Continue until response or max
days retries.
On receipt Record & update Update tracking file with received W4 and M4
rankings.
3.3.4 Acceptance Criteria
• Evaluation emails are dispatched automatically on Week 4 trigger.
• Reminder cadence (Day +3, Day +5) executes without manual intervention.
• Response status is tracked in real time and the tracking file is updated upon receipt.
• No duplicate emails are sent to a contact who has already responded.
• Month 4 evaluation and its reminder logic executes independently and correctly.
Confidential — AI Arena Competition 2026 Page 6 of 10

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | M4 + 5 |  | Reminder #2 |  | Second reminder. Continue until response or max |  |
|  | days |  |  |  | retries. |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
| On receipt |  |  | Record & update |  | Update tracking file with received W4 and M4 |  |
|  |  |  |  |  | rankings. |  |
|  |  |  |  |  |  |  |

## Page 7

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
4. Technical Requirements
4.1 Architecture Overview
Teams are free to choose their technology stack. The following guidance is provided to help
teams make informed decisions.
Requirement Guidance
Prioritise the use of Accenture internal or allowed tools(Amethyst,
AI / LLM Backend Office 365 etc). Use any available LLM API (e.g. Claude API via
Anthropic, Azure OpenAI, or local models).
Agent must be able to read from and write to the source files
Data Access
(Excel, SharePoint, or equivalent).
Communication Email dispatch capability required.
A CLI, web UI, or chat interface is acceptable. The interface must
Interface
be demonstrable to judges.
For recurring workflows (MyTE: bi-monthly, SLA: monthly), the
Scheduling agent must support scheduled or triggered execution. Cron jobs,
task schedulers, or manual trigger are all acceptable.
4.2 Non-Functional Requirements
• Reliability: Agent must complete a full workflow run without crashing. Partial failures
must be logged and reported.
• Accuracy: Data comparisons and report generation must be numerically exact. No
rounding or approximation in financial/SLA figures.
• Security: API keys and credentials must not be hardcoded. Use environment
variables or a secrets manager.
• Maintainability: Code must be documented with inline comments. A README must
be provided explaining setup and execution.
Confidential — AI Arena Competition 2026 Page 7 of 10

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Requirement |  |  | Guidance |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
| AI / LLM Backend |  |  |  | Prioritise the use of Accenture internal or allowed tools(Amethyst, |  |
|  |  |  |  | Office 365 etc). Use any available LLM API (e.g. Claude API via |  |
|  |  |  |  | Anthropic, Azure OpenAI, or local models). |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
| Data Access |  |  |  | Agent must be able to read from and write to the source files |  |
|  |  |  |  | (Excel, SharePoint, or equivalent). |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Communication |  |  | Email dispatch capability required. |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
| Interface |  |  |  | A CLI, web UI, or chat interface is acceptable. The interface must |  |
|  |  |  |  | be demonstrable to judges. |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
| Scheduling |  |  |  | For recurring workflows (MyTE: bi-monthly, SLA: monthly), the |  |
|  |  |  |  | agent must support scheduled or triggered execution. Cron jobs, |  |
|  |  |  |  | task schedulers, or manual trigger are all acceptable. |  |
|  |  |  |  |  |  |

## Page 8

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
5. Evaluation Framework
The PMO AI Agent will be evaluated at each checkpoint from W2-W5. Completion of
identified deliverables at each check will bring 50 points to the team(Total 200).
Criterion Description
Functional Completeness Does the agent correctly automate all required
steps for at least one workflow?
Accuracy Are discrepancy detections, calculations, and
reports numerically correct?
Automation Depth How much of the manual process is eliminated?
Fully automated > semi-automated > assisted.
Demo Quality Is the demo clear, live, and convincing? Can the
team answer technical questions?
6. Deliverables
Each team must submit the following at the Week 5:
# Deliverable Description Format
1 Working AI Agent Functional Agentic App with maximum Code repo
workflow.
2 README / Setup Step-by-step instructions to install, Markdown
Guide configure, and run the agent.
3 Live Demo 15–30 minute live demonstration of the Live / Video
agent in action in W5 Checkpoint
7. Competition Checkpoints
The PMO AI Agent development follows the 4-week checkpoint structure of the AI Arena
competition. Deliverables at each checkpoint are to be defined the teams and planning for
W2 to W5 should be submitted during W1. Each checkpoint(W2-W5) earns 50 points upon
successful delivery.
Week Dates Checkpoint Points
W1 22–28 Jun Planning —
Confidential — AI Arena Competition 2026 Page 8 of 10

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | Criterion |  |  | Description |
|  |  |  |  |  |
|  |  |  |  |  |
| Functional Completeness |  |  |  | Does the agent correctly automate all required steps for at least one workflow? |
|  |  |  |  |  |
|  |  |  |  |  |
| Accuracy |  |  |  | Are discrepancy detections, calculations, and reports numerically correct? |
|  |  |  |  |  |
|  |  |  |  |  |
| Automation Depth |  |  | How much of the manual process is eliminated? Fully automated > semi-automated > assisted. |  |
|  |  |  |  |  |
|  |  |  |  |  |
| Demo Quality |  |  |  | Is the demo clear, live, and convincing? Can the team answer technical questions? |
|  |  |  |  |  |

|  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | # |  |  | Deliverable |  |  | Description |  |  | Format |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
| 1 |  |  | Working AI Agent |  |  |  | Functional Agentic App with maximum |  | Code repo |  |  |
|  |  |  |  |  |  |  | workflow. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
| 2 |  |  |  | README / Setup |  |  | Step-by-step instructions to install, |  | Markdown |  |  |
|  |  |  |  | Guide |  |  | configure, and run the agent. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |
| 3 |  |  | Live Demo |  |  |  | 15–30 minute live demonstration of the |  | Live / Video |  |  |
|  |  |  |  |  |  |  | agent in action in W5 Checkpoint |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |

|  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Week |  |  | Dates |  |  | Checkpoint |  |  | Points |
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |
| W1 |  |  | 22–28 Jun |  |  | Planning |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |

## Page 9

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
W2 29 Jun – 5 Jul Checkpoint 1 +50
W3 6–12 Jul Checkpoint 2 +50
W4 13–19 Jul Checkpoint 3 +50
W5 20–24 Jul Checkpoint 4 +50
8. Constraints & Rules
• A functional PMO AI Agent is the mandatory deliverable.
• Application development should be done during the competition period (22 June – 24
July 2026). Pre-existing frameworks and libraries are allowed.
• Teams must use an LLM/AI component — pure rule-based automation without AI
does not qualify.
• API keys for external services must be managed securely. Keys must not be
committed to version control.
• The agent may be scoped to automate at least two workflows completely.
• Teams are encouraged to use real or representative sample data for demonstrations.
Actual production data must be anonymised.
9. Glossary
Term Definition
JH Jour Homme (person-hour) — unit of manual effort.
MyTE Accenture's timesheet and time-tracking system.
Capacitaire Capacity planning file used by the PMO team.
Astreintes On-call/standby duty assignments tracked in the Intervention File.
Week 4 and Month 4 evaluation trigger points in the Client
W4 / M4
Satisfaction Survey workflow.
Service Level Agreement — defines expected performance
SLA
thresholds.
Project Management Office — responsible for governance,
PMO
reporting, and operational PMO tasks.
Confidential — AI Arena Competition 2026 Page 9 of 10

|  |  |  |  |
| --- | --- | --- | --- |
| W2 | 29 Jun – 5 Jul | Checkpoint 1 | +50 |
|  |  |  |  |
|  |  |  |  |
| W3 | 6–12 Jul | Checkpoint 2 | +50 |
|  |  |  |  |
|  |  |  |  |
| W4 | 13–19 Jul | Checkpoint 3 | +50 |
|  |  |  |  |
|  |  |  |  |
| W5 | 20–24 Jul | Checkpoint 4 | +50 |
|  |  |  |  |

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Term |  |  | Definition |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | JH |  |  | Jour Homme (person-hour) — unit of manual effort. |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | MyTE |  |  | Accenture's timesheet and time-tracking system. |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Capacitaire |  |  | Capacity planning file used by the PMO team. |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  | Astreintes |  |  | On-call/standby duty assignments tracked in the Intervention File. |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
| W4 / M4 |  |  |  | Week 4 and Month 4 evaluation trigger points in the Client |  |
|  |  |  |  | Satisfaction Survey workflow. |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
| SLA |  |  |  | Service Level Agreement — defines expected performance |  |
|  |  |  |  | thresholds. |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
| PMO |  |  |  | Project Management Office — responsible for governance, |  |
|  |  |  |  | reporting, and operational PMO tasks. |  |
|  |  |  |  |  |  |

## Page 10

PMO AI Agent — Requirements & Specifications MATC Allianz |
2026
Large Language Model — the AI backbone of the agent (e.g.
LLM
Claude, GPT).
A resource being assigned to, moved between, or released from a
Squad movement
squad/project.
Good luck to all teams!
Build. Innovate. Win.
AI Arena — Team Challenge 2026 | MATC Allianz
Confidential — AI Arena Competition 2026 Page 10 of 10

|  |  |  |  |
| --- | --- | --- | --- |
| LLM |  | Large Language Model — the AI backbone of the agent (e.g. |  |
|  |  | Claude, GPT). |  |
|  |  |  |  |
|  |  |  |  |
| Squad movement |  | A resource being assigned to, moved between, or released from a |  |
|  |  | squad/project. |  |
|  |  |  |  |

|  |  |  |
| --- | --- | --- |
|  | Good luck to all teams! |  |
|  | Build. Innovate. Win. |  |
|  |  |  |
|  | AI Arena — Team Challenge 2026 | MATC Allianz |  |
|  |  |  |
