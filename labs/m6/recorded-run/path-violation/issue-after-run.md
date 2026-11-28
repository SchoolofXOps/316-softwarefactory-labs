Issue state after the run: CLOSED (closed later, during Teardown)

Labels: `needs-human`

The comment this run wrote is not saved. The pipeline keeps one comment per ticket and updates it in place, and the cancel run that followed on the same ticket replaced its text. What is left from this run is in `log-excerpt.txt`: the report job named the outcome `path_violation`, updated the existing comment, added `needs-human`, and printed the warning `path_violation. The run is green on purpose: the pipeline did what it is built to do.` The file list that reached the comment (`tests/test_workshops.py: Existing tests are the contract. Add a new test file instead of changing one.`) is the `BUILD_TEXT` line there.

The ticket after this run held `needs-human`, no `factory:build`, no branch and no pull request: the `publish` job was skipped.
