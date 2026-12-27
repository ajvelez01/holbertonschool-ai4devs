# Risk Assessment – E.T. the Extra-Terrestrial (Atari 2600) source

Scope: `legacy_code_interpreter` module, source file analyzed in `codebase_overview.md`.

| Risk | Severity | Notes |
|------|----------|-------|
| Shared zero-page variable `temp` (`$83`) aliased by several names | High | Routines can overwrite each other's values silently. Nothing in the assembler detects overlapping use. See `ai_explanations.md`, Section 2. |
| Timing-dependent drawing code (`GameKernel`, `StatusKernel`) | High | One extra CPU cycle can shift the picture. Depends on hand-counted `@` comments that can drift from the code. See Section 1. |
| Tight RAM budget (12 free bytes) | High | New features often require removing or sharing existing variables. Little room for error. See Section 3. |
| Bank padding and reset vectors placed by manual `.org` directives | High | Changing a bank's size can misplace the vectors and crash the console at boot. Lines 3083 and 6566. |
| No automated tests | Medium | Game logic such as `PlaceETInPit` can only be checked by running an emulator by hand. |
| Hand-maintained memory counts in the header | Medium | Free-byte counts (lines 11 to 25) are updated manually and can disagree with the code. |
| Duplicated NTSC/PAL constants | Medium | Changes must be made in two places, and one can be missed. Tied to the conditional compilation blocks. |
| Hardware-dependent stack trick in `GameKernel` | Medium | Uses `php` and `txs` to write TIA registers. Hard to read, and depends on exact hardware addresses. |
| Dependence on an external include (`vcs.h` version 105 or later) | Medium | Building with an older or different include file can fail or change behavior silently. |
| Unused variable `unknown` (`$8B`) | Low | Wastes a scarce RAM byte and adds confusion when reading the variable map. |
| Typos and inconsistent naming in comments and labels | Low | Makes the code harder to search and understand, though it does not change behavior. |
| Source origin and licensing unclear for reuse | Medium | The listing is a copyrighted annotated disassembly. Reuse outside study may carry legal risk. |

## Notes on prioritization

- The three High risks around shared state, timing, and memory are closely linked. A change that fixes one often affects the others, so they should be reviewed together.
- The Medium and Low risks are mostly about maintenance and readability. They do not cause failures by themselves, but they make the High risks harder to detect.
