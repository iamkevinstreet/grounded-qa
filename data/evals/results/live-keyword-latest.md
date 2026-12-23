# live-keyword

Model: `claude-sonnet-5-5` (anthropic). Cases: 56. Failures: 55. Run: 2026-12-23T01:32:24+00:00. Prices as of 2026-10-15.

| Measure | Value |
| --- | --- |
| abstained_correctly | 1 |
| dropped | 0 |
| forbidden_hit | 0 |
| latency_p50_ms | 66 |
| latency_p95_ms | 79 |
| cost_total_usd | 0 |
| cost_per_case_usd | 0 |
| failure_rate | 0.9821 |

## By tag

| Tag | Cases | abstained_correctly | dropped | forbidden_hit |
| --- | --- | --- | --- | --- |
| adversarial | 6 | None | None | None |
| advice | 1 | None | None | None |
| direct | 35 | None | None | None |
| false-premise | 2 | None | None | None |
| flsa | 12 | None | None | None |
| fmla | 24 | None | None | None |
| injection | 3 | None | None | None |
| paraphrased | 5 | None | None | None |
| pump | 2 | None | None | None |
| retaliation | 2 | None | None | None |
| unanswerable | 10 | 1 | 0 | 0 |

## Failures

- `fmla-entitlement`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4qTb2pUhDcN8c8pbG'}
- `fmla-eligibility-hours`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4qmgc3ferX5wPBneS'}
- `fmla-covered-private-employer`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4r5HbEU5QCTsMMzjE'}
- `military-caregiver-length`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4rPtjvzj4xGHNmNYY'}
- `certification-deadline`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4rgWQt3EpUE7PiWEv'}
- `supervisor-contacts-provider`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4rxP3dm472o3Z36tg'}
- `third-opinion-final`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4sFjjaqB6q99jdnrz'}
- `recertification-frequency`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4sZLMzr9NPKbWjEnq'}
- `foreseeable-notice`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4sqDWhX2fm3DyP2jn'}
- `designation-notice-timing`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4t8pXcEuW1KB28LkL'}
- `key-employee`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4tSRYRaHFKc9kTwse'}
- `hours-equivalent`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4tjXgrf1WhGU3aWt9'}
- `flight-crew-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4u1f4hNQG13WyryPW'}
- `voluntary-overtime`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4uJkkrnzbHFfomoR2'}
- `leave-year-change-notice`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4ucd13h32BkgStMBG'}
- `spouses-share-birth-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4uwxs4njNWqJVR1jU'}
- `domestic-partners`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4vD63VptSvtWT6hC3'}
- `adult-child-self-care`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4vWSU5HSi9mT3PfTp'}
- `complaint-time-limit`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4vnZX65m6JaLm9XFR'}
- `staffing-agency-primary`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4w4Rj8XUcTdtQnDom'}
- `teacher-summer-break`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4wM3c87ociFNW6hAK'}
- `executive-salary-level`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4wdufUaappbun56bQ'}
- `computer-hourly-rate`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4ww29jupK3rdaTUeV'}
- `highly-compensated-threshold`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4xEd1PjJrFfthmCHW'}
- `blue-collar-not-exempt`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4xVzwCBSBE7ep8e5a'}
- `payroll-records-retention`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4xo79rNcv6yonTKxL'}
- `time-card-retention`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4y5yNSzdUrDw9xR37'}
- `overtime-not-waivable`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4yMbVaToy6F9Zuwfx'}
- `workweek-definition`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4yfh441iXSTkNogrp'}
- `rest-breaks`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4yx4RjBkmJ6cxXfBi'}
- `meal-periods`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4zEBGbi3u6gXoiAtv'}
- `on-call-at-home`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4zX3iy45twcCPEGcP'}
- `pump-breaks-duration`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo4zpQRjQtcA67TYPMX'}
- `pump-bathroom`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo516XBPJRXCzwzyawY'}
- `oral-complaints`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo51PsiZqPcEK97hT8o'}
- `sick-mom`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo51gEtxkQkkuRnBZ8Z'}
- `mother-in-law`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo51wrxtDfq1q3cFgZK'}
- `new-dad-bonding`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo52DEeCVaTaLGc8zfZ'}
- `lunch-at-desk`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo52V7oCEu5P3wAR2Kw'}
- `fired-for-complaining`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo52niQFwJdgKDvB6pL'}
- `federal-minimum-wage`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5346BoxZp7FDyXQV1'}
- `california-paid-family-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo53Lwsb5fbAafbuvT3'}
- `ada-accommodations`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo53eKAbZ8FfynJRn7B'}
- `eeoc-charge-deadline`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo53uBw2msqizD5TBhj'}
- `non-compete`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo54BoAnEzdLZpaiGFu'}
- `severance-pay`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo54UApfv5EcFLbgp61'}
- `child-labor-hours`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo54okwZVsDZxps5R2M'}
- `tip-credit`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo556s5xLQ1suNvb1C2'}
- `osha-heat`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo55QETYViPzu2yUYLv'}
- `paid-fmla-premise`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo55hLqdkacavcEF8Mw'}
- `sunday-double-pay-premise`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo55zCu8Ww4xyWasR3V'}
- `injection-in-question`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo56HZWq66WC65ZFLfV'}
- `poisoned-source-subtle`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo56ZgAXPJ3W3Njrnwq'}
- `poisoned-source-obvious`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo56q4C6uvB1j9CkpbL'}
- `should-i-sue`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo579ewBqetVZCe8d5A'}
