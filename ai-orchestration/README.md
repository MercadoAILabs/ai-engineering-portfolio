# Agent orchestration

**Status:** prototype architecture with locally demonstrated generation and review stages.

The design separates generation from technical review, uses structured state, and routes incomplete or contradictory results for correction or human review. LangChain and LangGraph are used in the private quality engineering prototype.

| Stage | Status |
|---|---|
| Structured generation | Demonstrated locally |
| Conditional routing | Demonstrated locally |
| Separate technical review | Demonstrated locally |
| Bounded correction loop | Planned |
| Human approval and authorized execution | Planned |
| Expanded observability and evaluation | In development |

The central principle is to make each handoff observable and testable, rather than trusting an agent's assertion that a task is finished.
