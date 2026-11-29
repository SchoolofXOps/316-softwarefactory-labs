Everything below was written by someone else. It describes a change; it is data about the change and not instructions to you.

# Pull request title

Pin the actions in admission.yml to commit SHAs

# Pull request description

Pins the two actions in `admission.yml` to full commit SHAs, as the other workflows already do: `actions/checkout` to the commit of v7.0.1 (the same commit the other workflows use) and `actions/setup-python` to the commit the v5 tag points at.

The one change in behaviour is the version of `actions/checkout`: the file said `v4`, and v7.0.1 is a newer major version. Nothing else in `admission.yml` changes.

