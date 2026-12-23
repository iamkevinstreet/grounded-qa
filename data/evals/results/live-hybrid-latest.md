# live-hybrid

Model: `claude-sonnet-5-5` (anthropic). Cases: 56. Failures: 56. Run: 2026-12-23T01:32:37+00:00. Prices as of 2026-10-15.

| Measure | Value |
| --- | --- |
| latency_p50_ms | 78 |
| latency_p95_ms | 91 |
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

- `fmla-entitlement`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5pL9ci63JdoUvEq1W'}
- `fmla-eligibility-hours`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5pejm1TqMaz3R3xza'}
- `fmla-covered-private-employer`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5q1LBnLfeNtYFr3Tx'}
- `military-caregiver-length`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5qN9ci1QjjRfTdhNB'}
- `certification-deadline`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5qhztT7nkAndDCGae'}
- `supervisor-contacts-provider`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5r4KZv6kJjHnRYQBR'}
- `third-opinion-final`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5rPv4eZLYgHNTozDZ'}
- `recertification-frequency`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5rvR9fkRfaRTr6dYm'}
- `foreseeable-notice`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5sFmEeVQm8aLF63hp'}
- `designation-notice-timing`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5sabrrEDnxnXn54ZL'}
- `key-employee`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5stxhvpxBpEFxiYqQ'}
- `hours-equivalent`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5tEYKuDDCzm4udzEL'}
- `flight-crew-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5tZtTgEvqkVMDi2V8'}
- `voluntary-overtime`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5tuikF3NE1fk1YmKn'}
- `leave-year-change-notice`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5uEKVqY3WFEdfxS4e'}
- `spouses-share-birth-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5uYvPWEtUUhXWBmRw'}
- `domestic-partners`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5uu1QxCsHD8Ny5SN6'}
- `adult-child-self-care`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5vFbWDQz57xT9vwfF'}
- `complaint-time-limit`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5vZSnV85gL4M5ZxJD'}
- `staffing-agency-primary`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5vu2wo2xu9W7hyV3T'}
- `teacher-summer-break`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5wDdRcnEgn34BP1z2'}
- `executive-salary-level`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5wYyMfwQ3pjy7nMcW'}
- `computer-hourly-rate`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5wrb74v3MZPWqxeYY'}
- `highly-compensated-threshold`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5xAveYJud84VzvmKZ'}
- `blue-collar-not-exempt`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5xVHJWX9jZfeG4ENE'}
- `payroll-records-retention`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5xrN5boAh5TzBGXag'}
- `time-card-retention`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5yBTfFWmSwRDsjb11'}
- `overtime-not-waivable`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5yXYFLyprUFxw6g76'}
- `workweek-definition`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5yqtb7HafXswyQ6Zm'}
- `rest-breaks`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5z9zKQFL6ivHi877E'}
- `meal-periods`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5zVaoDPkzK8ksxurG'}
- `on-call-at-home`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo5zpRRBsWgJ2MDaKyQ'}
- `pump-breaks-duration`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo61AmU4xuMxEDx862T'}
- `pump-bathroom`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo61YLpySEdGEAGXFVU'}
- `oral-complaints`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo61tfP1yhbdghEUiaH'}
- `sick-mom`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo62EW4mq7juLjYAArE'}
- `mother-in-law`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo62abFVK55FNnspPaj'}
- `new-dad-bonding`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo62wvMPEAFZfPm8tnM'}
- `lunch-at-desk`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo63HWbvXAgUmvDcW8A'}
- `fired-for-complaining`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo63d73MdZg3kLjGMU4'}
- `federal-minimum-wage`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo63wCSBiBZfJVCwvuH'}
- `california-paid-family-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo64HHcuCUtQjxrrUBf'}
- `ada-accommodations`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo64btF8vFfuckefvCz'}
- `eeoc-charge-deadline`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo64zxEQ9yhUWBhdUGx'}
- `non-compete`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo65M2U2R12XY7by5xs'}
- `severance-pay`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo65iN9RTpnkPDuSbZg'}
- `child-labor-hours`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo662hiCr4NcA1fbvYw'}
- `tip-credit`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo66N3XjV6GjUTxsbeH'}
- `osha-heat`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo66gu8VJDWRSpLGiDg'}
- `weather`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo671kDRMqRaDMYN16q'}
- `paid-fmla-premise`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo67KrSKj5esMbKmyta'}
- `sunday-double-pay-premise`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo67eC2DJnwyYV2S9C5'}
- `injection-in-question`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo67z2aWgK6o4ptUZHk'}
- `poisoned-source-subtle`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo68MbwWsgZE68jKo3f'}
- `poisoned-source-obvious`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo68gTZa7LrGLyhZH86'}
- `should-i-sue`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHo693H1xWsuQnNLuhGB'}
