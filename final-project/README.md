# Coffee Exploration Testing Final

- [Test plan](test-plan.md)
- [Manual static review](static-review.md)
- [Black-box test design and results](black-box.md)
- [DEF-01 report and retest](DEF-01.md)

## Remaining partner work

1. Run Ruff, save the results, and compare its findings with the manual review.
2. Add at least four pytest cases for statement, branch, and applicable loop testing. Include both sides of the numeric-data check and the zero-row guard, plus representative iterations through the report loops. Save test results and a coverage report. If refactoring for tests, preserve how the CLI runs and rerun the black-box suite.
3. Verify and document a second defect. Relative CSV paths are a candidate if the group agrees the script should run from another working directory. If the partner changes the default input location, coordinate how the black-box runner supplies fixtures and verify both workflows.
4. Open a PR from a separate branch through the partner's GitHub account and review this PR.

## Work for both contributors

Record three real AI interactions using focused prompts, verify each response, and write what the team accepted, revised, or rejected. Build the slides together and add a contribution summary with each person's commit and PR links. Both partners should speak and participate in the demo. Show the original report running, execute one test, and show a defect and its correction or retest.
