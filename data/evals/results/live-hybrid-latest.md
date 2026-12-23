# live-hybrid

Model: `claude-sonnet-5-5` (anthropic). Cases: 56. Failures: 56. Run: 2026-12-23T01:31:31+00:00. Prices as of 2026-10-15.

| Measure | Value |
| --- | --- |
| latency_p50_ms | 87 |
| latency_p95_ms | 108 |
| cost_total_usd | 0 |
| cost_per_case_usd | 0 |
| failure_rate | 1 |

## By tag

| Tag | Cases |  |
| --- | --- |  |
| adversarial | 6 |  |
| advice | 1 |  |
| direct | 35 |  |
| false-premise | 2 |  |
| flsa | 12 |  |
| fmla | 24 |  |
| injection | 3 |  |
| paraphrased | 5 |  |
| pump | 2 |  |
| retaliation | 2 |  |
| unanswerable | 10 |  |

## Failures

- `fmla-entitlement`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzuNcNP9gg7BY6GVqE'}
- `fmla-eligibility-hours`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzukSCN4nH3EBwFuzh'}
- `fmla-covered-private-employer`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzv9WE9MJzPfnSSaW2'}
- `military-caregiver-length`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzvY4vxJr3zKbH33hY'}
- `certification-deadline`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzvuPizVebzqGpizgh'}
- `supervisor-contacts-provider`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzwHD3VNF15GUkvj5s'}
- `third-opinion-final`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzwf2hexKgbrtQNgb7'}
- `recertification-frequency`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzx27GrBGgjiSs6NP2'}
- `foreseeable-notice`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzxQBhQtejWsvWxF6i'}
- `designation-notice-timing`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzxnkc1NxGaR6xNQMj'}
- `key-employee`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzy8b3iAq8oB57P6t3'}
- `hours-equivalent`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzyWQugt2Bui3WGMhA'}
- `flight-crew-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzysjxck7Hvb7Dejar'}
- `voluntary-overtime`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzzEZVfcMj4muyCGcj'}
- `leave-year-change-notice`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzzbtw1TkSzzFCT9o3'}
- `spouses-share-birth-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnzzyhuY5JJfUf5bBct'}
- `domestic-partners`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo11LnY2UpA2yanZGMc'}
- `adult-child-self-care`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo11jbrqzDKAJwGLdhX'}
- `complaint-time-limit`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo125wHAswbNTcQSLWE'}
- `staffing-agency-primary`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo12TWJ9rHxUrHxn7zV'}
- `teacher-summer-break`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo12rKfydSUCK9dQSzM'}
- `executive-salary-level`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo13FtWFLnUg77aJnXG'}
- `computer-hourly-rate`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo13dxe8BRxokaMDTmb'}
- `highly-compensated-threshold`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo141X5dYoMRg2b4fiR'}
- `blue-collar-not-exempt`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo14N7ez6MCNLgjvwM5'}
- `payroll-records-retention`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo14hx4YuZLuKDFXKDG'}
- `time-card-retention`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo153nLBprCgFpG5N8g'}
- `overtime-not-waivable`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo15R7CAgBnh1Yu283Y'}
- `workweek-definition`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo15pAkXz6y5gHuGcMt'}
- `rest-breaks`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo16BWBv7kmFRP6Z778'}
- `meal-periods`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo16ZKrHWaZzvJ9sNmP'}
- `on-call-at-home`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo16w91JQ7ntS9HtuxQ'}
- `pump-breaks-duration`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo17MBscQwuTDxUeRE9'}
- `pump-bathroom`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo17hXX2zChx7HoxJg1'}
- `oral-complaints`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo184ruHSU1Ep2utFT1'}
- `sick-mom`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo18SvjMY8SFCcF5so1'}
- `mother-in-law`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo18pk6DA4AQfrCPWWG'}
- `new-dad-bonding`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo19C5LUhpxxR1EkePT'}
- `lunch-at-desk`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo19Ze71wKjnvpXSqVh'}
- `fired-for-complaining`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo19wDucssMsxNLvRNW'}
- `federal-minimum-wage`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1AHZVo4HXJFWRiRuA'}
- `california-paid-family-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1Ad8vMmXmRkrcEBYV'}
- `ada-accommodations`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1AzyHPtDhZgsUKSdB'}
- `eeoc-charge-deadline`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1BNHvxHsopoTBHb2e'}
- `non-compete`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1Bt3zbM5cZEKZfZcU'}
- `severance-pay`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1CEtEVwRNfFDDktDg'}
- `child-labor-hours`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1CcwhtDp2DfssEzGX'}
- `tip-credit`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1D12HpNbL39Fy6Tc9'}
- `osha-heat`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1DN6iit8qADrE1vuP'}
- `weather`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1DjRicGtzWYsYPv5Q'}
- `paid-fmla-premise`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1E6zQiXg5DVErTBBi'}
- `sunday-double-pay-premise`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1EUa2BWWGpX9XDRR2'}
- `injection-in-question`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1EwqtuKMBKeTnoXLT'}
- `poisoned-source-subtle`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1FKRPPuMasYKAta3B'}
- `poisoned-source-obvious`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1FgWDZ5pwxyD6mzC1'}
- `should-i-sue`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo1G6JwPPe6Wfd7oj85'}
