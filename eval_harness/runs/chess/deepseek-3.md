# ferryman eval scorecard — chess-opening-coach

Generated: 2026-12-23 20:00:06
Cases: 40

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | deepinfra | 75% | reasonFaithfulness | 47944 ms | $0.0017 |
| short_tactics_rating_beginner_0014 | deepinfra | 50% | exactMove, reasonFaithfulness | 45660 ms | $0.0018 |
| short_tactics_rating_beginner_0003 | deepinfra | 75% | reasonFaithfulness | 6371 ms | $0.0003 |
| short_tactics_rating_beginner_0094 | deepinfra | 50% | exactMove, reasonFaithfulness | 59612 ms | $0.0025 |
| short_tactics_rating_beginner_0035 | deepinfra | 75% | reasonFaithfulness | 12378 ms | $0.0006 |
| short_tactics_rating_intermediate_0031 | deepinfra | 75% | reasonFaithfulness | 88515 ms | $0.0010 |
| short_tactics_rating_intermediate_0028 | deepinfra | 75% | reasonFaithfulness | 10481 ms | $0.0005 |
| short_tactics_rating_intermediate_0017 | deepinfra | 75% | reasonFaithfulness | 19121 ms | $0.0007 |
| short_tactics_rating_intermediate_0094 | deepinfra | 50% | exactMove, reasonFaithfulness | 61609 ms | $0.0022 |
| short_tactics_rating_intermediate_0013 | deepinfra | 75% | reasonFaithfulness | 53551 ms | $0.0019 |
| short_tactics_rating_advanced_0086 | deepinfra | 50% | exactMove, reasonFaithfulness | 22027 ms | $0.0009 |
| short_tactics_rating_advanced_0094 | deepinfra | 50% | exactMove, reasonFaithfulness | 12629 ms | $0.0006 |
| short_tactics_rating_advanced_0069 | deepinfra | 75% | reasonFaithfulness | 5158 ms | $0.0003 |
| short_tactics_rating_advanced_0011 | deepinfra | 25% | forbiddenPhrases, exactMove, reasonFaithfulness | 68903 ms | $0.0025 |
| short_tactics_rating_advanced_0075 | deepinfra | 25% | forbiddenPhrases, exactMove, reasonFaithfulness | 44009 ms | $0.0017 |
| short_tactics_rating_expert_0054 | deepinfra | 50% | exactMove, reasonFaithfulness | 87240 ms | $0.0010 |
| short_tactics_rating_expert_0004 | deepinfra | 50% | exactMove, reasonFaithfulness | 64740 ms | $0.0025 |
| short_tactics_rating_expert_0003 | deepinfra | 75% | reasonFaithfulness | 7116 ms | $0.0004 |
| short_tactics_rating_expert_0011 | deepinfra | 75% | reasonFaithfulness | 14221 ms | $0.0006 |
| short_tactics_rating_expert_0027 | deepinfra | 50% | exactMove, reasonFaithfulness | 63555 ms | $0.0025 |
| position_judgement_advantage_0029 | deepinfra | 67% | readability | 3841 ms | $0.0002 |
| position_judgement_advantage_0064 | deepinfra | 67% | evalBand | 4406 ms | $0.0003 |
| position_judgement_advantage_0077 | deepinfra | 67% | evalBand | 5559 ms | $0.0003 |
| position_judgement_advantage_0003 | deepinfra | 67% | evalBand | 4373 ms | $0.0003 |
| position_judgement_disadvantage_0071 | deepinfra | 67% | evalBand | 4290 ms | $0.0002 |
| position_judgement_disadvantage_0025 | deepinfra | 100% | — | 9939 ms | $0.0004 |
| position_judgement_disadvantage_0091 | deepinfra | 67% | evalBand | 4857 ms | $0.0002 |
| position_judgement_disadvantage_0083 | deepinfra | 67% | readability | 3640 ms | $0.0002 |
| position_judgement_losing_0089 | deepinfra | 67% | evalBand | 11640 ms | $0.0005 |
| position_judgement_losing_0069 | deepinfra | 67% | evalBand | 3818 ms | $0.0002 |
| position_judgement_losing_0053 | deepinfra | 67% | evalBand | 15170 ms | $0.0006 |
| position_judgement_losing_0028 | deepinfra | 67% | evalBand | 15850 ms | $0.0006 |
| position_judgement_neutral_0057 | deepinfra | 67% | evalBand | 5469 ms | $0.0003 |
| position_judgement_neutral_0075 | deepinfra | 67% | evalBand | 2353 ms | $0.0001 |
| position_judgement_neutral_0035 | deepinfra | 100% | — | 2805 ms | $0.0002 |
| position_judgement_neutral_0000 | deepinfra | 67% | evalBand | 3787 ms | $0.0002 |
| position_judgement_winning_0097 | deepinfra | 33% | forbiddenPhrases, evalBand | 4869 ms | $0.0002 |
| position_judgement_winning_0020 | deepinfra | 67% | evalBand | 2872 ms | $0.0002 |
| position_judgement_winning_0089 | deepinfra | 67% | evalBand | 2716 ms | $0.0002 |
| position_judgement_winning_0054 | deepinfra | 67% | evalBand | 3009 ms | $0.0002 |

**Overall rule pass rate: 64%**

## Per-provider summary

| Provider | Cases | Errors | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|---|
| deepinfra | 40 | 0 | 64% | 22752 ms | $0.0008 | 2026-12-23 |
