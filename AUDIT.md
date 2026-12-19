# Review of the Git sandbox

The entire tree at `cd30d4f` was a six-byte README headed “test”. There were no features, instructions, tests, build or license. Its local checkout lives in a Git sandbox. There is no evidence of an intended product, so this stays a place to try Git and Actions.

Use temporary repositories for the exercises. Test branch isolation and an archive round trip, including a working change that must stay out of the archive. Make a reproducible export of the committed tree and check it on every push. Keep it local, with read-only CI permissions and no deployment or credentials. The cost is a few local Git calls, with no server to maintain.
