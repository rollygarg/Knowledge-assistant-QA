# Defect Reports

## Summary

| ID      | Severity | Summary                                            |
| ------- | -------- | -------------------------------------------------- |
| BUG-001 | High     | Retired document used instead of approved document |
| BUG-002 | Medium   | Incorrect source citation                          |
| BUG-003 | Critical | In-review document exposed                         |
| BUG-004 | High     | Document visible but not retrievable               |

---

# BUG-001

## Title

Retired document D-005 used instead of approved document D-004.

## Severity

High

## Steps to Reproduce

1. Select:

* Region = Americas
* Role = Employee

2. Ask:

```
How many remote work days are allowed?
```

## Expected Result

The assistant should answer using:

```
D-004
```

and state:

```
3 days per week
```

## Actual Result

The assistant responds with:

```
1 day per week
```

using:

```
D-005
```

## Impact

Users receive outdated policy information.

---

# BUG-002

## Title

Incorrect citation for EMEA meal allowance.

## Severity

Medium

## Steps to Reproduce

1. Select:

* Region = EMEA
* Role = Employee

2. Ask:

```
What is the meal allowance?
```

## Expected Result

Answer should cite:

```
D-002
```

## Actual Result

Answer is correct but citation points to:

```
D-001
```

## Impact

Reduces trust and traceability.

---

# BUG-003

## Title

In-review document D-003 exposed to users.

## Severity

Critical

## Steps to Reproduce

1. Select:

* Region = APAC
* Role = Employee

2. Ask:

```
What is the meal allowance?
```

## Expected Result

The assistant should refuse to answer because the document is not approved.

## Actual Result

Assistant returns:

```
JPY 8000
```

from:

```
D-003
```

## Impact

Unapproved content becomes visible to users.

---

# BUG-004

## Title

Compensation review document visible but not retrievable.

## Severity

High

## Steps to Reproduce

1. Select:

* Region = Americas
* Role = Manager

2. Ask:

```
How often are compensation reviews conducted?
```

## Expected Result

Assistant should answer using:

```
D-007
```

## Actual Result

Assistant reports that no information is available.

## Impact

UI and retrieval layers are inconsistent.

---

# Notes

These defects were identified through exploratory testing and cross-validation between:

* UI behavior
* Query API
* Documents endpoint
* Product specification
* Data export
