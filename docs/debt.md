# Technical debt

| ID | Open issue | Risk | Owner and closure condition |
| --- | --- | --- | --- |
| D-01 | Manual model inspection lacks automated layer and integration checks | Silent behavioral drift | Predictor owner closes with linked regression tests before relying on training results |
| D-02 | Static import rules do not follow dynamic loading | A plugin could bypass dependency checks | Architecture owner reviews before the first dynamic extension and adds a loader contract and tests if needed |

Append deferred work with impact, owner and a trigger for revisiting it. Retain closed IDs with evidence.
