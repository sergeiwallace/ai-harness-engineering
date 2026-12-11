# The keep rule, run through every outcome

`scripts/page_score.py <baseline run> <candidate run>` was run on two real verdict files from the
`846a23a` run: the graders page and the beginner on-ramp page. Each candidate below is a copy of
those files with one verdict edited by hand, and the edited row says so in its reason. Step 3 is
not edited: the second reading is a real call to the judge.

| Step | What changed | Exit | Meaning |
|---|---|---|---|
| 1 | Nothing | 0 | keep |
| 2 | One judged criterion now fails | 3 | hold until it is judged once more |
| 3 | The second reading passes | 0 | keep: the drop did not repeat |
| 4 | The second reading also fails | 4 | revert |
| 5 | A gate fails | 4 | revert at once: gates are measured, not judged |
| 6 | A criterion that failed now passes | 0 | keep |
| 7 | The runs have different judge ids | 2 | refused: scores are never compared across judges |

## Transcript

### 1. The same run on both sides: keep

```text
| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/20-loop-engineering/beginner-on-ramp.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/graders.html | 1/5 (7 of 12) | 1/5 (7 of 12) |  |

keep: no page scores lower than the kept version
exit 0
```

### 2. Criterion 9 edited to fail on one page: hold, and the criterion is listed for a second reading

```text
| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/20-loop-engineering/beginner-on-ramp.html | 2/5 (10 of 12) | 2/5 (9 of 12) | 9 now fails (drop, awaiting a second reading) |
| /sections/24-evaluations/graders.html | 1/5 (7 of 12) | 1/5 (7 of 12) |  |

hold: 1 dropped criteria await a confirming call (page_judge.py confirm)
exit 3
```

`needed.json`:

```json
[
 {
  "slug": "sections-20-loop-engineering-beginner-on-ramp",
  "criterion": 9
 }
]
```

### 3. The second reading is a real model call. The page does hold depth, so it passes and the drop does not stand: keep

```text
sections-20-loop-engineering-beginner-on-ramp: criterion 9 first fail, second pass
{"calls": 1, "input_tokens": 71, "output_tokens": 89, "cache_read_tokens": 0, "cache_write_tokens": 6849, "cost_usd": 0.03994}
| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/20-loop-engineering/beginner-on-ramp.html | 2/5 (10 of 12) | 2/5 (10 of 12) |  |
| /sections/24-evaluations/graders.html | 1/5 (7 of 12) | 1/5 (7 of 12) |  |

keep: no page scores lower than the kept version
exit 0
```

### 4. Both readings edited to fail: revert

```text
| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/20-loop-engineering/beginner-on-ramp.html | 2/5 (10 of 12) | 2/5 (9 of 12) | 9 now fails (drop) |
| /sections/24-evaluations/graders.html | 1/5 (7 of 12) | 1/5 (7 of 12) |  |

revert: 1 page(s) score lower than the kept version
exit 4
```

### 5. A gate edited to fail. Gates are decided in code, so there is no second reading: revert

```text
| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/20-loop-engineering/beginner-on-ramp.html | 2/5 (10 of 12) | 1/5 (9 of 12) | 1 now fails (drop) |
| /sections/24-evaluations/graders.html | 1/5 (7 of 12) | 1/5 (7 of 12) |  |

revert: 1 page(s) score lower than the kept version
exit 4
```

### 6. A failed criterion edited to pass: keep

```text
| Page | Before | After | Criteria that changed |
|---|---|---|---|
| /sections/20-loop-engineering/beginner-on-ramp.html | 2/5 (10 of 12) | 3/5 (11 of 12) | 6 now passes |
| /sections/24-evaluations/graders.html | 1/5 (7 of 12) | 1/5 (7 of 12) |  |

keep: no page scores lower than the kept version
exit 0
```

### 7. The other run carries another judge id: refused

```text
refused: the runs were judged by different judges (judge-0000000000000000, judge-a68b56752fb2ef5f)
exit 2
```
