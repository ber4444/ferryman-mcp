# ferryman eval scorecard — chess-opening-coach

Generated: 2026-12-23 19:56:02
Cases: 40

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | gemini | 50% | exactMove, reasonFaithfulness | 1379 ms | $0.0007 |
| short_tactics_rating_beginner_0014 | gemini | 75% | reasonFaithfulness | 1667 ms | $0.0010 |
| short_tactics_rating_beginner_0003 | gemini | 50% | exactMove, reasonFaithfulness | 1779 ms | $0.0010 |
| short_tactics_rating_beginner_0094 | gemini | 75% | reasonFaithfulness | 2270 ms | $0.0015 |
| short_tactics_rating_beginner_0035 | gemini | 50% | exactMove, reasonFaithfulness | 2199 ms | $0.0013 |
| short_tactics_rating_intermediate_0031 | gemini | 75% | reasonFaithfulness | 3711 ms | $0.0025 |
| short_tactics_rating_intermediate_0028 | gemini | 75% | reasonFaithfulness | 2047 ms | $0.0012 |
| short_tactics_rating_intermediate_0017 | gemini | 75% | reasonFaithfulness | 2095 ms | $0.0014 |
| short_tactics_rating_intermediate_0094 | gemini | 25% | exactMove, reasonFaithfulness, readability | 1119 ms | $0.0007 |
| short_tactics_rating_intermediate_0013 | gemini | 75% | reasonFaithfulness | 2107 ms | $0.0011 |
| short_tactics_rating_advanced_0086 | gemini | 50% | exactMove, reasonFaithfulness | 2474 ms | $0.0016 |
| short_tactics_rating_advanced_0094 | gemini | 25% | exactMove, reasonFaithfulness, readability | 1468 ms | $0.0008 |
| short_tactics_rating_advanced_0069 | gemini | 75% | reasonFaithfulness | 2067 ms | $0.0012 |
| short_tactics_rating_advanced_0011 | gemini | 50% | exactMove, reasonFaithfulness | 2344 ms | $0.0011 |
| short_tactics_rating_advanced_0075 | gemini | 75% | reasonFaithfulness | 3268 ms | $0.0020 |
| short_tactics_rating_expert_0054 | gemini | 50% | exactMove, reasonFaithfulness | 2681 ms | $0.0017 |
| short_tactics_rating_expert_0004 | gemini | 75% | reasonFaithfulness | 2136 ms | $0.0013 |
| short_tactics_rating_expert_0003 | gemini | 50% | exactMove, reasonFaithfulness | 1268 ms | $0.0008 |
| short_tactics_rating_expert_0011 | gemini | 75% | reasonFaithfulness | 2937 ms | $0.0019 |
| short_tactics_rating_expert_0027 | gemini | 50% | exactMove, reasonFaithfulness | 1711 ms | $0.0010 |
| position_judgement_advantage_0029 | gemini | 100% | — | 1794 ms | $0.0011 |
| position_judgement_advantage_0064 | gemini | 33% | evalBand, readability | 1387 ms | $0.0008 |
| position_judgement_advantage_0077 | gemini | 33% | evalBand, readability | 1382 ms | $0.0008 |
| position_judgement_advantage_0003 | gemini | 100% | — | 1549 ms | $0.0009 |
| position_judgement_disadvantage_0071 | gemini | 33% | evalBand, readability | 1179 ms | $0.0006 |
| position_judgement_disadvantage_0025 | gemini | 67% | evalBand | 1692 ms | $0.0011 |
| position_judgement_disadvantage_0091 | gemini | 33% | evalBand, readability | 1417 ms | $0.0009 |
| position_judgement_disadvantage_0083 | gemini | 100% | — | 1898 ms | $0.0013 |
| position_judgement_losing_0089 | gemini | 67% | evalBand | 1231 ms | $0.0008 |
| position_judgement_losing_0069 | gemini | 67% | evalBand | 1704 ms | $0.0009 |
| position_judgement_losing_0053 | gemini | 33% | evalBand, readability | 1453 ms | $0.0008 |
| position_judgement_losing_0028 | gemini | 67% | evalBand | 1242 ms | $0.0008 |
| position_judgement_neutral_0057 | gemini | 100% | — | 943 ms | $0.0007 |
| position_judgement_neutral_0075 | gemini | 100% | — | 1290 ms | $0.0008 |
| position_judgement_neutral_0035 | gemini | 33% | evalBand, readability | 1054 ms | $0.0006 |
| position_judgement_neutral_0000 | gemini | 33% | evalBand, readability | 1508 ms | $0.0009 |
| position_judgement_winning_0097 | gemini | 100% | — | 1257 ms | $0.0007 |
| position_judgement_winning_0020 | gemini | 33% | evalBand, readability | 1506 ms | $0.0009 |
| position_judgement_winning_0089 | gemini | 67% | evalBand | 1526 ms | $0.0009 |
| position_judgement_winning_0054 | gemini | 33% | evalBand, readability | 1435 ms | $0.0009 |

**Overall rule pass rate: 61%**

## Per-provider summary

| Provider | Cases | Errors | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|---|
| gemini | 40 | 0 | 61% | 1779 ms | $0.0011 | 2026-12-23 |
