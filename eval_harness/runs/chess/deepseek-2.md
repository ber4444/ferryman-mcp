# ferryman eval scorecard — chess-opening-coach

Generated: 2026-12-23 19:58:33
Cases: 40

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | deepinfra | 50% | forbiddenPhrases, reasonFaithfulness | 8401 ms | $0.0004 |
| short_tactics_rating_beginner_0014 | deepinfra | 50% | exactMove, reasonFaithfulness | 64025 ms | $0.0025 |
| short_tactics_rating_beginner_0003 | deepinfra | 50% | exactMove, reasonFaithfulness | 6771 ms | $0.0003 |
| short_tactics_rating_beginner_0094 | deepinfra | 50% | exactMove, reasonFaithfulness | 20231 ms | $0.0010 |
| short_tactics_rating_beginner_0035 | deepinfra | 50% | exactMove, reasonFaithfulness | 8751 ms | $0.0003 |
| short_tactics_rating_intermediate_0031 | deepinfra | 50% | exactMove, reasonFaithfulness | 37734 ms | $0.0016 |
| short_tactics_rating_intermediate_0028 | deepinfra | 75% | reasonFaithfulness | 43465 ms | $0.0017 |
| short_tactics_rating_intermediate_0017 | deepinfra | 50% | exactMove, reasonFaithfulness | 29693 ms | $0.0012 |
| short_tactics_rating_intermediate_0094 | deepinfra | 75% | exactMove | 5221 ms | $0.0002 |
| short_tactics_rating_intermediate_0013 | deepinfra | 75% | reasonFaithfulness | 50327 ms | $0.0020 |
| short_tactics_rating_advanced_0086 | deepinfra | 50% | exactMove, reasonFaithfulness | 61784 ms | $0.0025 |
| short_tactics_rating_advanced_0094 | deepinfra | 50% | exactMove, reasonFaithfulness | 62213 ms | $0.0025 |
| short_tactics_rating_advanced_0069 | deepinfra | 50% | exactMove, reasonFaithfulness | 40081 ms | $0.0016 |
| short_tactics_rating_advanced_0011 | deepinfra | 50% | exactMove, reasonFaithfulness | 21500 ms | $0.0008 |
| short_tactics_rating_advanced_0075 | deepinfra | 25% | forbiddenPhrases, exactMove, reasonFaithfulness | 36517 ms | $0.0015 |
| short_tactics_rating_expert_0054 | deepinfra | 50% | exactMove, reasonFaithfulness | 66284 ms | $0.0025 |
| short_tactics_rating_expert_0004 | deepinfra | 50% | exactMove, reasonFaithfulness | 62369 ms | $0.0025 |
| short_tactics_rating_expert_0003 | deepinfra | 75% | reasonFaithfulness | 5847 ms | $0.0003 |
| short_tactics_rating_expert_0011 | deepinfra | 75% | reasonFaithfulness | 19575 ms | $0.0008 |
| short_tactics_rating_expert_0027 | deepinfra | 50% | exactMove, reasonFaithfulness | 66416 ms | $0.0025 |
| position_judgement_advantage_0029 | deepinfra | 33% | evalBand, readability | 4208 ms | $0.0002 |
| position_judgement_advantage_0064 | deepinfra | 67% | evalBand | 18838 ms | $0.0008 |
| position_judgement_advantage_0077 | deepinfra | 67% | evalBand | 59675 ms | $0.0024 |
| position_judgement_advantage_0003 | deepinfra | 67% | evalBand | 5146 ms | $0.0003 |
| position_judgement_disadvantage_0071 | deepinfra | 67% | evalBand | 2897 ms | $0.0002 |
| position_judgement_disadvantage_0025 | deepinfra | 67% | evalBand | 4317 ms | $0.0002 |
| position_judgement_disadvantage_0091 | deepinfra | 67% | evalBand | 3792 ms | $0.0002 |
| position_judgement_disadvantage_0083 | deepinfra | 67% | evalBand | 3641 ms | $0.0002 |
| position_judgement_losing_0089 | deepinfra | 67% | evalBand | 6499 ms | $0.0003 |
| position_judgement_losing_0069 | deepinfra | 67% | evalBand | 4704 ms | $0.0002 |
| position_judgement_losing_0053 | deepinfra | 67% | evalBand | 55298 ms | $0.0025 |
| position_judgement_losing_0028 | deepinfra | 67% | evalBand | 6179 ms | $0.0003 |
| position_judgement_neutral_0057 | deepinfra | 100% | — | 12257 ms | $0.0005 |
| position_judgement_neutral_0075 | deepinfra | 100% | — | 6300 ms | $0.0003 |
| position_judgement_neutral_0035 | deepinfra | 100% | — | 3686 ms | $0.0002 |
| position_judgement_neutral_0000 | deepinfra | 100% | — | 4626 ms | $0.0003 |
| position_judgement_winning_0097 | deepinfra | 67% | evalBand | 3933 ms | $0.0002 |
| position_judgement_winning_0020 | deepinfra | 67% | evalBand | 2865 ms | $0.0002 |
| position_judgement_winning_0089 | deepinfra | 67% | evalBand | 3491 ms | $0.0002 |
| position_judgement_winning_0054 | deepinfra | 67% | evalBand | 4021 ms | $0.0002 |

**Overall rule pass rate: 63%**

## Per-provider summary

| Provider | Cases | Errors | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|---|
| deepinfra | 40 | 0 | 63% | 23339 ms | $0.0010 | 2026-12-23 |
