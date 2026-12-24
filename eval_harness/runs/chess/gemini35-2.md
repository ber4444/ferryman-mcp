# ferryman eval scorecard — chess-opening-coach

Generated: 2026-12-23 19:55:56
Cases: 40

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | gemini | 50% | exactMove, reasonFaithfulness | 1860 ms | $0.0010 |
| short_tactics_rating_beginner_0014 | gemini | 75% | reasonFaithfulness | 2530 ms | $0.0016 |
| short_tactics_rating_beginner_0003 | gemini | 50% | exactMove, reasonFaithfulness | 1946 ms | $0.0012 |
| short_tactics_rating_beginner_0094 | gemini | 75% | reasonFaithfulness | 5064 ms | $0.0036 |
| short_tactics_rating_beginner_0035 | gemini | 25% | exactMove, reasonFaithfulness, readability | 1905 ms | $0.0010 |
| short_tactics_rating_intermediate_0031 | gemini | 50% | exactMove, reasonFaithfulness | 2251 ms | $0.0014 |
| short_tactics_rating_intermediate_0028 | gemini | 75% | reasonFaithfulness | 1812 ms | $0.0011 |
| short_tactics_rating_intermediate_0017 | gemini | 50% | exactMove, reasonFaithfulness | 2143 ms | $0.0012 |
| short_tactics_rating_intermediate_0094 | gemini | 75% | exactMove | 2500 ms | $0.0015 |
| short_tactics_rating_intermediate_0013 | gemini | 75% | reasonFaithfulness | 2278 ms | $0.0013 |
| short_tactics_rating_advanced_0086 | gemini | 50% | exactMove, reasonFaithfulness | 2890 ms | $0.0020 |
| short_tactics_rating_advanced_0094 | gemini | 50% | exactMove, reasonFaithfulness | 1174 ms | $0.0007 |
| short_tactics_rating_advanced_0069 | gemini | 50% | exactMove, reasonFaithfulness | 2397 ms | $0.0016 |
| short_tactics_rating_advanced_0011 | gemini | 50% | exactMove, reasonFaithfulness | 2095 ms | $0.0012 |
| short_tactics_rating_advanced_0075 | gemini | 50% | exactMove, reasonFaithfulness | 1678 ms | $0.0010 |
| short_tactics_rating_expert_0054 | gemini | 50% | exactMove, reasonFaithfulness | 2958 ms | $0.0022 |
| short_tactics_rating_expert_0004 | gemini | 50% | exactMove, reasonFaithfulness | 2336 ms | $0.0014 |
| short_tactics_rating_expert_0003 | gemini | 50% | reasonFaithfulness, readability | 1090 ms | $0.0006 |
| short_tactics_rating_expert_0011 | gemini | 75% | reasonFaithfulness | 1648 ms | $0.0010 |
| short_tactics_rating_expert_0027 | gemini | 50% | exactMove, reasonFaithfulness | 2135 ms | $0.0013 |
| position_judgement_advantage_0029 | gemini | 67% | evalBand | 1535 ms | $0.0010 |
| position_judgement_advantage_0064 | gemini | 33% | evalBand, readability | 1209 ms | $0.0007 |
| position_judgement_advantage_0077 | gemini | 67% | evalBand | 1372 ms | $0.0008 |
| position_judgement_advantage_0003 | gemini | 100% | — | 1500 ms | $0.0009 |
| position_judgement_disadvantage_0071 | gemini | 33% | evalBand, readability | 1116 ms | $0.0005 |
| position_judgement_disadvantage_0025 | gemini | 67% | evalBand | 1418 ms | $0.0009 |
| position_judgement_disadvantage_0091 | gemini | 33% | evalBand, readability | 1171 ms | $0.0006 |
| position_judgement_disadvantage_0083 | gemini | 33% | evalBand, readability | 1555 ms | $0.0009 |
| position_judgement_losing_0089 | gemini | 33% | evalBand, readability | 1277 ms | $0.0008 |
| position_judgement_losing_0069 | gemini | 67% | evalBand | 1476 ms | $0.0009 |
| position_judgement_losing_0053 | gemini | 67% | evalBand | 1589 ms | $0.0010 |
| position_judgement_losing_0028 | gemini | 33% | evalBand, readability | 964 ms | $0.0005 |
| position_judgement_neutral_0057 | gemini | 67% | readability | 1718 ms | $0.0009 |
| position_judgement_neutral_0075 | gemini | 67% | evalBand | 1620 ms | $0.0009 |
| position_judgement_neutral_0035 | gemini | 67% | readability | 1513 ms | $0.0008 |
| position_judgement_neutral_0000 | gemini | 100% | — | 1636 ms | $0.0009 |
| position_judgement_winning_0097 | gemini | 100% | — | 1327 ms | $0.0007 |
| position_judgement_winning_0020 | gemini | 67% | evalBand | 1161 ms | $0.0007 |
| position_judgement_winning_0089 | gemini | 67% | evalBand | 1431 ms | $0.0008 |
| position_judgement_winning_0054 | gemini | 67% | evalBand | 1311 ms | $0.0008 |

**Overall rule pass rate: 59%**

## Per-provider summary

| Provider | Cases | Errors | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|---|
| gemini | 40 | 0 | 59% | 1814 ms | $0.0011 | 2026-12-23 |
