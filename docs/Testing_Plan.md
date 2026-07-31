# Testing Plan for Python — BMX Club Points Calculator

What was tested?  | Input                          | Expected Outcome                                              | Actual Outcome | Modification
------------------+--------------------------------+---------------------------------------------------------------+----------------+-----------------------
(not a test — pre-coding plan)

## Pre-coding testing plan (per module)

### Module 1 — POINTS table / calculate_tally
| Test | Input | Expected Outcome |
|------|-------|------------------|
| Place 1 | [1] | 5 |
| Place 2 | [2] | 3 |
| Place 3 | [3] | 1 |
| Place 4 | [4] | 0 |
| Mid-pack | [10] | 0 |
| DNQ | [0] | 0 |
| Mixed sample | [1,1,4,2] | 5+5+0+3 = 13 |
| All DNQ | [0,0,0,0] | 0 |
| Back-end boundary | [50] | 0 |
| Out-of-range | [-1] / [51] | rejected |

### Module 2 — get_integer validation
| Test | Input | Expected Outcome |
|------|-------|------------------|
| Valid integer | 7 | returns 7 |
| Out of range | -1 / 51 / 100 | re-prompts |
| Float | "4.5" | re-prompts |
| Text | "abc" | re-prompts |
| Blank | "" | re-prompts |

### Module 3 — not_blank validation
| Test | Input | Expected Outcome |
|------|-------|------------------|
| Normal name | "John Smith" | returns name |
| Blank / whitespace | "" / "   " | re-prompts |
| Only control chars | "\\\\x07\\\\x08" | re-prompts |

### Module 4 — get_yes_no restart loop
| Test | Input | Expected Outcome |
|------|-------|------------------|
| Yes | "y" / "yes" | True, run another team |
| No  | "n" / "no" | False, exit |
| Other | "maybe" | re-prompts |

### Module 5 — File output (.txt / .csv)
| Test | Input | Expected Outcome |
|------|-------|------------------|
| Run sample Team RED | full team | RED.txt exists, RED.csv exists, contents match screen |
| Filename uses team name | run twice with different team names | Two different files (TeamA.txt, TeamB.txt) |

### Module 6 — End-to-end integration
| Test | Input | Expected Outcome |
|------|-------|------------------|
| Sample Team RED from brief | exact sample placings | tally grid matches brief (13/3/4/5/7/0) |
| 8 riders × 6 races | various data | processes correctly with no index error |
| Restart loop with mixed valid/invalid input | multiple invalid attempts, then valid | program keeps asking until valid, then continues |
