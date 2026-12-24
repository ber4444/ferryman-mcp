# ferryman eval scorecard — chess-opening-coach

Generated: 2026-12-23 20:05:32
Cases: 40

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | deepinfra | 50% | forbiddenPhrases, reasonFaithfulness | 30799 ms | $0.0012 |
| short_tactics_rating_beginner_0014 | deepinfra | 0% | blank reply (8192 output tokens used) | 67597 ms | $0.0025 |
| short_tactics_rating_beginner_0003 | deepinfra | 75% | reasonFaithfulness | 18029 ms | $0.0008 |
| short_tactics_rating_beginner_0094 | deepinfra | 0% | blank reply (8192 output tokens used) | 65763 ms | $0.0025 |
| short_tactics_rating_beginner_0035 | deepinfra | 0% | blank reply (8192 output tokens used) | 60213 ms | $0.0025 |
| short_tactics_rating_intermediate_0031 | deepinfra | 0% | blank reply (8192 output tokens used) | 66668 ms | $0.0025 |
| short_tactics_rating_intermediate_0028 | deepinfra | 50% | forbiddenPhrases, reasonFaithfulness | 36580 ms | $0.0014 |
| short_tactics_rating_intermediate_0017 | deepinfra | 0% | blank reply (8192 output tokens used) | 68919 ms | $0.0025 |
| short_tactics_rating_intermediate_0094 | deepinfra | 0% | blank reply (8192 output tokens used) | 71786 ms | $0.0025 |
| short_tactics_rating_intermediate_0013 | deepinfra | 0% | blank reply (8192 output tokens used) | 66702 ms | $0.0025 |
| short_tactics_rating_advanced_0086 | deepinfra | 0% | blank reply (8192 output tokens used) | 70092 ms | $0.0025 |
| short_tactics_rating_advanced_0094 | deepinfra | 0% | blank reply (8192 output tokens used) | 66614 ms | $0.0025 |
| short_tactics_rating_advanced_0069 | deepinfra | 75% | reasonFaithfulness | 43569 ms | $0.0017 |
| short_tactics_rating_advanced_0011 | deepinfra | 0% | blank reply (8192 output tokens used) | 69942 ms | $0.0025 |
| short_tactics_rating_advanced_0075 | deepinfra | 0% | blank reply (8192 output tokens used) | 67631 ms | $0.0025 |
| short_tactics_rating_expert_0054 | deepinfra | 0% | blank reply (8192 output tokens used) | 68535 ms | $0.0025 |
| short_tactics_rating_expert_0004 | deepinfra | 0% | blank reply (8192 output tokens used) | 74439 ms | $0.0025 |
| short_tactics_rating_expert_0003 | deepinfra | 75% | reasonFaithfulness | 12440 ms | $0.0005 |
| short_tactics_rating_expert_0011 | deepinfra | 0% | blank reply (8192 output tokens used) | 75313 ms | $0.0025 |
| short_tactics_rating_expert_0027 | deepinfra | 0% | blank reply (8192 output tokens used) | 72888 ms | $0.0025 |
| position_judgement_advantage_0029 | deepinfra | 0% | blank reply (8192 output tokens used) | 71437 ms | $0.0025 |
| position_judgement_advantage_0064 | deepinfra | 0% | blank reply (8192 output tokens used) | 72898 ms | $0.0025 |
| position_judgement_advantage_0077 | deepinfra | 0% | blank reply (8192 output tokens used) | 71255 ms | $0.0025 |
| position_judgement_advantage_0003 | deepinfra | 0% | blank reply (8192 output tokens used) | 71746 ms | $0.0025 |
| position_judgement_disadvantage_0071 | deepinfra | 0% | blank reply (8192 output tokens used) | 74170 ms | $0.0025 |
| position_judgement_disadvantage_0025 | deepinfra | 0% | blank reply (8192 output tokens used) | 74024 ms | $0.0025 |
| position_judgement_disadvantage_0091 | deepinfra | 0% | blank reply (8192 output tokens used) | 69598 ms | $0.0025 |
| position_judgement_disadvantage_0083 | deepinfra | 0% | blank reply (8192 output tokens used) | 44859 ms | $0.0025 |
| position_judgement_losing_0089 | deepinfra | 0% | blank reply (8192 output tokens used) | 76351 ms | $0.0025 |
| position_judgement_losing_0069 | deepinfra | 100% | — | 57104 ms | $0.0020 |
| position_judgement_losing_0053 | deepinfra | 0% | blank reply (8192 output tokens used) | 69946 ms | $0.0025 |
| position_judgement_losing_0028 | deepinfra | 0% | blank reply (8192 output tokens used) | 71552 ms | $0.0025 |
| position_judgement_neutral_0057 | deepinfra | 0% | blank reply (8192 output tokens used) | 74384 ms | $0.0025 |
| position_judgement_neutral_0075 | deepinfra | 0% | blank reply (8192 output tokens used) | 78073 ms | $0.0025 |
| position_judgement_neutral_0035 | deepinfra | 67% | readability | 14578 ms | $0.0006 |
| position_judgement_neutral_0000 | deepinfra | 100% | — | 6530 ms | $0.0003 |
| position_judgement_winning_0097 | deepinfra | 0% | blank reply (8192 output tokens used) | 67292 ms | $0.0025 |
| position_judgement_winning_0020 | deepinfra | 0% | blank reply (8192 output tokens used) | 71910 ms | $0.0025 |
| position_judgement_winning_0089 | deepinfra | 0% | blank reply (8192 output tokens used) | 75438 ms | $0.0025 |
| position_judgement_winning_0054 | deepinfra | 33% | forbiddenPhrases, evalBand | 53922 ms | $0.0019 |

**Overall rule pass rate: 16%**

## Per-provider summary

| Provider | Cases | Errors | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|---|
| deepinfra | 40 | 31 | 16% | 61039 ms | $0.0022 | 2026-12-23 |
