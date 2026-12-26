# Codebase Overview - E.T. the Extra-Terrestrial (Atari 2600)

## Codebase
- Name: E.T. the Extra-Terrestrial (1982), Atari 2600 source code
- Language: 6502 assembly
- Source: annotated listing, analyzed, labeled and commented by Dennis Debro
- File analyzed: single source file, 6,577 lines

## Age
- Original release: 1982 (designed by Howard Scott Warshaw, developed in roughly 5 weeks)
- Annotated version last updated: July 18, 2006. This date refers to the labels and comments added to the listing, not to changes in the game itself.
- Age as of 2026: about 44 years since release, about 20 years since the last annotation update.

## Size
- Lines of code: 6,577 lines in one file, including comments, constant definitions, and data tables (graphics, colors, sound).
- Memory: 116 bytes of RAM used, 12 bytes free.
- ROM: two 4 KB banks. Free space is 49 bytes total in NTSC (25 in bank 0, 24 in bank 1) and 47 bytes total in PAL (23 and 24).

## Dependencies
- Assembler: source uses 6502 assembler directives (`processor`, `include`, `SEG`, `.org`, `.rorg`), so it must be built with a compatible assembler.
- Header files: `macro.h` and `vcs.h`. The source requires `vcs.h` version 105 or greater.
- Target hardware: Atari 2600 (VCS). Uses the TIA chip for graphics and sound, and the RIOT chip for RAM and timers.
- Build option: `COMPILE_VERSION` selects NTSC or PAL. Both versions are in the same file.
- External libraries: none.

## Pain Points
- **Shared variable address:** `temp` (`$83`) is reused by more than ten named variables, such as `powerZoneIndex`, `loopCount`, `pointsTensValue`, and `totalCandyCollected`. Changing one can silently change another.
- **Unused or undocumented variable:** `unknown` (`$8B`) is noted in the header as unused, and a comment in the code says the value is "not used in the game".
- **Timing-dependent code:** drawing routines depend on exact CPU cycle counts, written as comments (for example `; 3 = @41`). Changing instruction order can break the display.
- **Low-readability bit tricks:** state is stored with `rol`, `ror`, and `txs` instead of clearly named flags.
- **Duplicated configuration:** color and timing constants are defined twice, once for NTSC and once for PAL. Changes must be made in both blocks.
- **No automated tests:** the repository contains no test files. Verification requires running the game in an emulator or on hardware.
- **Typos in names and comments:** for example `PsuedoRandomValueIncTable` and `NECK_DECENDING`. Minor, but they make searching harder.
- **Tight memory budget:** only 12 bytes of RAM and 47 to 49 bytes of ROM remain, so new features are very constrained.
