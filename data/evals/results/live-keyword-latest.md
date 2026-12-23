# live-keyword

Model: `claude-sonnet-5-5` (anthropic). Cases: 56. Failures: 55. Run: 2026-12-23T01:31:14+00:00. Prices as of 2026-10-15.

| Measure | Value |
| --- | --- |
| abstained_correctly | 1 |
| dropped | 0 |
| forbidden_hit | 0 |
| latency_p50_ms | 77 |
| latency_p95_ms | 90 |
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

- `fmla-entitlement`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyhwkV6yCvFMqpL26A'}
- `fmla-eligibility-hours`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyiH6ExyCmuRpZWqcL'}
- `fmla-covered-private-employer`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyidBebff4WJJNR85p'}
- `military-caregiver-length`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyizzymoRzbpPAQKoS'}
- `certification-deadline`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyjL6i5T3gURraud5Y'}
- `supervisor-contacts-provider`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyjgBkp6VdRJFjga2H'}
- `third-opinion-final`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyk2GxCnEWkoRJS2oi'}
- `recertification-frequency`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnykLcVcTYLNh3uHRtG'}
- `foreseeable-notice`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyknerJhw5HisCncr4'}
- `designation-notice-timing`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnym7zRT46HVLK4XHBU'}
- `key-employee`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnymSqdiwAbhU4zgRF6'}
- `hours-equivalent`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnymkCUF1VkB5VCC95W'}
- `flight-crew-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyn4JBooiCVTMsLoE5'}
- `voluntary-overtime`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnynPQB4xmPw4VwvzPQ'}
- `leave-year-change-notice`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnynizFPUAyBx4zR9mC'}
- `spouses-share-birth-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyo5pkB1TmCoBp94k3'}
- `domestic-partners`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyoTPf88sQ9rCBnaZY'}
- `adult-child-self-care`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyokzhE6JEL3KkDa8f'}
- `complaint-time-limit`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyp75ioX929NkCuDqU'}
- `staffing-agency-primary`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnypSS2qfdhtBYMGhEv'}
- `teacher-summer-break`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnypokHtrsxTfBGfrfq'}
- `executive-salary-level`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyq8bw7pjA9DvyMXZ9'}
- `computer-hourly-rate`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyqShgFLguTPdCxmfA'}
- `highly-compensated-threshold`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyqmJLuXjFQqqv5Wyp'}
- `blue-collar-not-exempt`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyr6e4Y9eH2au8PQ7y'}
- `payroll-records-retention`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyrQzZyiprhhtJnSCx'}
- `time-card-retention`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyrkazGZ8f8CDRMrPy'}
- `overtime-not-waivable`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnys5RypDmjk6mHYvFg'}
- `workweek-definition`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnysRWbqvzXAWCfmp29'}
- `rest-breaks`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnysm77Z7YWrRHy8n25'}
- `meal-periods`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyt5wbwebiUHx96DFm'}
- `on-call-at-home`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnytRYGF6TsmZBq7Hbt'}
- `pump-breaks-duration`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnytkP9rzDVNKYo35xS'}
- `pump-bathroom`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyu4z2v8zoDnitm2jL'}
- `oral-complaints`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyuNazcYbAttSwiYRy'}
- `sick-mom`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyuifsC61k6HwrDSFj'}
- `mother-in-law`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyv3mN8bsr2n84eZjH'}
- `new-dad-bonding`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyvN7XKWCR9yo8Q2mi'}
- `lunch-at-desk`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyvihQ7JbFTatsB464'}
- `fired-for-complaining`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyw4nzKWCD7sq26tKq'}
- `federal-minimum-wage`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnywPtCymLXyLyxgNZW'}
- `california-paid-family-leave`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnywiEaHgQ8H1YhVL8p'}
- `ada-accommodations`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyx3pi2iiy9wcCYsVy'}
- `eeoc-charge-deadline`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyxRu1ro2mkMQYJP54'}
- `non-compete`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyxmUu7eWKwxkaVo5k'}
- `severance-pay`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyy8ZLUpxBTzT22k8x'}
- `child-labor-hours`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyySuKHKFfoPhBpM66'}
- `tip-credit`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyymWdwAeUjmzNF5Jc'}
- `osha-heat`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyz6M8tkfuZMJpgwcP'}
- `paid-fmla-premise`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyzRx6ZMQuSLYg1LUe'}
- `sunday-double-pay-premise`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnyzomjCT8DJPRQSjwP'}
- `injection-in-question`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnz19MdrQnzSepVR6KZ'}
- `poisoned-source-subtle`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnz1UwUiWfL1WVCZq22'}
- `poisoned-source-obvious`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnz1pnXMtzv1r3ZK8oP'}
- `should-i-sue`: AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}, 'request_id': 'req_011CiHnz2AsBAnUszQXDPTQP'}
