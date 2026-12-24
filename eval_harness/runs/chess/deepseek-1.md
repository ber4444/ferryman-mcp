# ferryman eval scorecard — chess-opening-coach

Generated: 2026-12-23 19:57:00
Cases: 40

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | deepinfra | 75% | reasonFaithfulness | 9433 ms | $0.0005 |
| short_tactics_rating_beginner_0014 | deepinfra | 50% | exactMove, reasonFaithfulness | 61870 ms | $0.0025 |
| short_tactics_rating_beginner_0003 | deepinfra | 50% | exactMove, reasonFaithfulness | 11773 ms | $0.0005 |
| short_tactics_rating_beginner_0094 | deepinfra | 75% | reasonFaithfulness | 18746 ms | $0.0008 |
| short_tactics_rating_beginner_0035 | deepinfra | 50% | exactMove, reasonFaithfulness | 5760 ms | $0.0003 |
| short_tactics_rating_intermediate_0031 | deepinfra | 25% | forbiddenPhrases, exactMove, reasonFaithfulness | 66884 ms | $0.0025 |
| short_tactics_rating_intermediate_0028 | deepinfra | 50% | forbiddenPhrases, reasonFaithfulness | 23876 ms | $0.0010 |
| short_tactics_rating_intermediate_0017 | deepinfra | 50% | forbiddenPhrases, reasonFaithfulness | 31947 ms | $0.0013 |
| short_tactics_rating_intermediate_0094 | deepinfra | 50% | exactMove, reasonFaithfulness | 61651 ms | $0.0025 |
| short_tactics_rating_intermediate_0013 | deepinfra | 50% | exactMove, reasonFaithfulness | 64148 ms | $0.0025 |
| short_tactics_rating_advanced_0086 | deepinfra | 50% | exactMove, reasonFaithfulness | 27778 ms | $0.0011 |
| short_tactics_rating_advanced_0094 | deepinfra | 50% | exactMove, reasonFaithfulness | 47172 ms | $0.0019 |
| short_tactics_rating_advanced_0069 | deepinfra | 75% | reasonFaithfulness | 25690 ms | $0.0011 |
| short_tactics_rating_advanced_0011 | deepinfra | 50% | exactMove, reasonFaithfulness | 8921 ms | $0.0004 |
| short_tactics_rating_advanced_0075 | deepinfra | 75% | reasonFaithfulness | 2652 ms | $0.0002 |
| short_tactics_rating_expert_0054 | deepinfra | 50% | exactMove, reasonFaithfulness | 14382 ms | $0.0006 |
| short_tactics_rating_expert_0004 | deepinfra | 50% | exactMove, reasonFaithfulness | 36888 ms | $0.0015 |
| short_tactics_rating_expert_0003 | deepinfra | 50% | exactMove, reasonFaithfulness | 22899 ms | $0.0009 |
| short_tactics_rating_expert_0011 | deepinfra | 50% | exactMove, reasonFaithfulness | 65518 ms | $0.0025 |
| short_tactics_rating_expert_0027 | deepinfra | 75% | reasonFaithfulness | 18441 ms | $0.0008 |
| position_judgement_advantage_0029 | deepinfra | 67% | evalBand | 3506 ms | $0.0002 |
| position_judgement_advantage_0064 | deepinfra | 67% | evalBand | 3628 ms | $0.0002 |
| position_judgement_advantage_0077 | deepinfra | 100% | — | 3714 ms | $0.0002 |
| position_judgement_advantage_0003 | deepinfra | 100% | — | 11480 ms | $0.0005 |
| position_judgement_disadvantage_0071 | deepinfra | 67% | evalBand | 4616 ms | $0.0003 |
| position_judgement_disadvantage_0025 | deepinfra | 100% | — | 12084 ms | $0.0005 |
| position_judgement_disadvantage_0091 | deepinfra | 67% | evalBand | 6787 ms | $0.0003 |
| position_judgement_disadvantage_0083 | deepinfra | 67% | evalBand | 3736 ms | $0.0002 |
| position_judgement_losing_0089 | deepinfra | 100% | — | 2918 ms | $0.0002 |
| position_judgement_losing_0069 | deepinfra | 100% | — | 7649 ms | $0.0004 |
| position_judgement_losing_0053 | deepinfra | 67% | evalBand | 2719 ms | $0.0002 |
| position_judgement_losing_0028 | deepinfra | 67% | evalBand | 4195 ms | $0.0002 |
| position_judgement_neutral_0057 | deepinfra | 67% | evalBand | 8043 ms | $0.0004 |
| position_judgement_neutral_0075 | deepinfra | 100% | — | 4405 ms | $0.0002 |
| position_judgement_neutral_0035 | deepinfra | 100% | — | 2597 ms | $0.0002 |
| position_judgement_neutral_0000 | deepinfra | 100% | — | 2147 ms | $0.0001 |
| position_judgement_winning_0097 | deepinfra | 100% | — | 5176 ms | $0.0002 |
| position_judgement_winning_0020 | deepinfra | 67% | evalBand | 3623 ms | $0.0002 |
| position_judgement_winning_0089 | deepinfra | 67% | evalBand | 4240 ms | $0.0002 |
| position_judgement_winning_0054 | deepinfra | 67% | evalBand | 3220 ms | $0.0002 |

**Overall rule pass rate: 68%**

## Per-provider summary

| Provider | Cases | Errors | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|---|
| deepinfra | 40 | 0 | 68% | 18172 ms | $0.0008 | 2026-12-23 |
