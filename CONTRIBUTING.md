# Working on ChargeFlow

This is a four-person Software Engineering lab project. The steps below are our proposed review process.

1. **Choose a task.** Open an issue for one change. Include the lab deliverable, any affected [requirement IDs](docs/labs/01-project-scope.md#requirements) and the expected result.
2. **Create a branch.** Start from the current `main`. Use a short name such as `docs/queue-rules` or `test/parallel-starts`.
3. **Update the evidence.** When a requirement changes, update its [acceptance scenario](tests/acceptance.md). For a simulation change, add a regression test and run `python -m unittest discover -s tests -v`.
4. **Ask a teammate to review.** Link the issue in the pull request, summarize the change and include test output or a diagram preview. Ask the reviewer to check how the change affects the other modules.

Keep personal details, private lab submissions, credentials and raw course materials out of the public repository. Use synthetic data in all examples.
