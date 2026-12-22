# AskMe manifest fixtures

The Adaptive3 and Adaptive4 `fixtures/askme-question-set/op.yaml` files are
byte-for-byte copies of `ops/question-set/op.yaml` from `colony-2/askme` at
`4c33130f7f2eefc5ffa2e31a1ebd05266eff085e`. Their SHA-256 digest is
`c0fe8a95f63b27bae49d25d7893290eaccd003978ff6bd796dab625c8488e1dc`.

The native runner confines each binding to its suite directory, so each
generation has its own copy. These are test fixtures, not runtime Git
verification or a substitute for testing deployment routing. Keep both copies
in sync with the authored selectors and update the scripted packets if the
schema changes. The cases use real input and output preparation but do not
fetch or launch the bound provider.
