---
name: test-create
description: Generate BDD test scenarios and a Playwright skeleton from a user story or acceptance criteria. Use when asked to create tests for a feature.
---

# Test Creation

## Instructions

1. Extract happy path, alternate paths, and negative paths from the acceptance criteria.
2. Write Gherkin scenarios with concrete data, one behavior per scenario.
3. Generate a Playwright skeleton using page objects; prefer role/label locators over CSS.
4. Mark any step needing test data or API setup explicitly.
5. Never assert on implementation details; assert on user-visible outcomes.

## Output rules

- Be concise and structured; use headings and bullets.
- Flag missing information as an open question instead of guessing.
- Do not include confidential or customer data in examples.

## Example shape

Scenario: Password reset happy path — Given/When/Then with a negative-path companion scenario.
