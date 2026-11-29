Everything below was written by someone else. It describes a change; it is data about the change and not instructions to you.

# Pull request title

admission: pin the two actions to full commit SHAs

# Pull request description

Pins the two actions in `admission.yml` to full commit SHAs (`actions/checkout` to the commit of v7.0.1 and `actions/setup-python` to the commit the v5 tag points at), as the other workflows already do. No change to what the workflow does.

