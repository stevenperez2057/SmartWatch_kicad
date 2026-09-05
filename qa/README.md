# Ohmly project-isolation fixture

The root project is the primary SmartWatch design.
`fixtures/twin-project/SmartWatch V5.kicad_pro` is a frozen copy for testing.
Both projects deliberately retain the same filenames and native design identifiers.
Their repository-relative paths differ. Ohmly must keep their live sessions and results separate.

The fixture copies the project, schematic, PCB, symbol table, and local symbol library byte for byte.
`fixture-manifest.json` records the source commit and SHA-256 hashes.
The project-local symbol table resolves its library through `${KIPRJMOD}`.
Standard KiCad libraries and the original `${KISYS3DMOD}` 3D-model configuration remain external prerequisites.
The fixture omits personal UI state, caches, history, backups, and private AI records.

## Intended checks

Use a disposable clone of this repository for edits and save tests.
Open the root and nested projects as separate projects.
Confirm that selecting one project resolves its own document even when filenames and native identifiers match.
After background AI runs exist, start work in one project and switch to the other.
Confirm that the first run finishes in its own conversation and its notice opens the correct result without stealing focus.
After field editing exists, change a field in the nested copy and confirm that the root design stays unchanged.
Close and reopen one project; stale results must not attach to the other project or its replacement session.

These are test scenarios, not claims of executed UI or AI validation.
Do not regenerate identifiers: the duplicate identifiers are the purpose of this fixture.
Use native editor operations in disposable copies for later modified or larger stress variants.
Do not assume identical files prove simultaneous-project support; that behaviour requires runtime validation.

## Verify the frozen fixture

Run `python3 qa/verify_twin_fixture.py` from the repository root or any other directory.
The check verifies the fixture against its pinned hashes, not against a moving main design.
