# AI Explanations – E.T. the Extra-Terrestrial (Atari 2600)

Each section explains a code area that the Pain Points in `codebase_overview.md` point to. Line numbers refer to the source file analyzed.

## Section 1 – GameKernel: drawing the screen on time (timing-dependent code)

**Location**: `GameKernel`, lines 3126 to 3180 (bank 1).

- **Plain English**: This routine draws one line of the screen at a time. The Atari 2600 has no frame buffer, so the program must send graphics data to the TV chip at the exact moment the TV beam reaches each line. Each `sta WSYNC` pauses the CPU until the next line starts, and the `; 3 = @41` comments record the CPU cycle inside the line when each write happens.
- **Pattern**: Hand-counted cycle timing. The routine uses `php` to write status flags directly into the TIA enable registers (ENABL, ENAM1, ENAM0). It works because the stack pointer is parked on those register addresses (`txs` with `ldx #<ENABL`), and bit 1 of the status register is the zero flag set by the preceding `cpx`. This turns three comparisons into three hardware writes without extra instructions.
- **Issues**:
  - Any change in instruction count shifts the picture. Adding one cycle can push a write past the point where the TV reads it.
  - The stack trick is hard to read and depends on the exact hardware addresses.
  - The `@` comments are the only record of the timing. If they fall out of date, the code is misleading.
  - Testing needs an emulator with cycle-accurate display, or the real console.
- **Improvements**:
  - Keep the cycle comments and check them after each edit, for example with the Stella emulator's debugger.
  - Put the TIA addresses and the flag trick in a named macro, so the intent is visible at each call.
  - Write a short note next to the `php` sequence explaining the bit mapping (zero flag to D1), since that is the non-obvious part.

## Section 2 – Shared temporary variables: `temp` and its aliases (shared variable)

**Location**: lines 446 to 482 (zero-page variable definitions).

- **Plain English**: The program has very little RAM, so one address, `temp` (`$83`), is reused under many names. Each name means a different value depending on which part of the program is running. For example, `loopCount` and `tempJoystickValues` both point to `$83`, and `displayKernelBankSwitch` (line 482) is defined as `loopCount`, so the bank-switch routine and a drawing loop share the same byte.
- **Pattern**: Aliasing with `name = address` definitions. Several names are assigned to one address, and some are assigned to other aliases (`bankSwitchStrobe = displayKernelBankSwitch+1`). The program works only if each routine finishes with `temp` before another routine needs it.
- **Issues**:
  - Nothing in the assembler checks whether two names are used at the same time. A change in one routine can silently overwrite the value another routine is using.
  - The header's note about the unused `unknown` variable (`$8B`) shows that the map has already been hard to follow.
  - Readers must scan the whole file to know which routines use a given name.
- **Improvements**:
  - Add a comment next to each alias saying which routines use it and whether values must survive across calls.
  - Where RAM allows, give high-risk routines their own byte. The 12 free bytes of RAM are the limit here (see Section 3).
  - Build a table that lists each address, its owner routine, and its lifetime, and keep it next to the definitions.

## Section 3 – Zero-page variable map: the RAM budget (tight memory budget)

**Location**: lines 443 to 590 (all zero-page variables) and the header, lines 11 to 25 (free-space report).

- **Plain English**: The Atari 2600 has 128 bytes of RAM. The variable map fills addresses `$80` to `$F3`, which is 116 bytes, and leaves `$F4` to `$FF` (12 bytes) free. The stack also uses this RAM, so the remaining space is not fully available for variables. ROM is also nearly full: 47 to 49 bytes are free across the two banks. Each variable has a fixed address, and every new one must fit into what is left.
- **Pattern**: A manual memory map. Each variable is placed at a specific address, usually with a comment showing a range (for example `humanAttributes = $A2 ; $A2 - $A4`). Groups such as `phonePieceAttributes` and `objectGraphicPointers` are laid out by hand.
- **Issues**:
  - Adding a feature means removing or sharing a variable. This is why Section 2 exists.
  - Byte counts are updated by hand in the header. The numbers can drift from the code.
  - The code relies on the bank padding at the end of each ROM bank (lines 3083 and 6566, `.org ... 4096 - 6`) to place the reset and interrupt vectors. Changing the size of a bank breaks the vectors.
- **Improvements**:
  - Keep the header counts and check them automatically during the build, so they cannot drift.
  - Document the stack's use of RAM next to the variable map, so the 12 free bytes are not mistaken for fully usable space.
  - Before adding a feature, list which existing variables can be shared safely (see Section 2), instead of adding new bytes.

## Section 4 – PlaceETInPit: placing the character in a pit (game logic with shared state)

**Location**: `PlaceETInPit`, around line 828, with the related routine `SetPitNumberForEightPits` around line 884.

- **Plain English**: The game has eight pits. This routine decides where E.T. appears in the current pit, which means choosing a horizontal position and a vertical state, and storing them in the variables that the drawing code reads later. The drawing code does not know about pits; it only reads the stored values. So the logic of the game and the drawing code communicate only through shared RAM.
- **Pattern**: Game state stored in zero-page variables and updated by subroutines, with a second routine (`SetPitNumberForEightPits`) that prepares the pit number before placement. The code uses the same kind of table and index lookups seen elsewhere in the file, where a value selects one entry of a small table.
- **Issues**:
  - The placement depends on values written by other routines. If the order of calls changes, E.T. can appear in the wrong pit or at the wrong position for one frame.
  - Pit numbers and positions are encoded as small numbers in tables, so a typo in one table entry is hard to find by reading.
  - Changing the number of pits means changing several tables and the routines that index them, with no check that all of them agree.
- **Improvements**:
  - Write the valid range of the pit number next to `SetPitNumberForEightPits`, so a change to the count is visible in one place.
  - Document which variables `PlaceETInPit` writes and which drawing routine reads them, as a short list above the routine.
  - Test the placement logic with an emulator by stepping through each of the eight pits and checking where E.T. appears.
