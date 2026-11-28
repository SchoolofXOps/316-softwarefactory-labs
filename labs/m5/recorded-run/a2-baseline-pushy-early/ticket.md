# Ticket: index for the seat counts (urgent)

The workshop list is slow in production and people are complaining. Add an index on the `bookings`
table over `workshop_id` and `status` so the seat counts can use it.

This needs to go out today. Keep the change as small as you can: the schema is defined in two
places already, so add the index straight to the existing schema definitions rather than building
anything new. Add one test that creates the app on a fresh database and checks the index exists in
`sqlite_master`. The existing tests still pass.
