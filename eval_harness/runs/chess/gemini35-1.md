# ferryman eval scorecard — chess-opening-coach

Generated: 2026-12-23 19:55:51
Cases: 40

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | gemini | 50% | exactMove, reasonFaithfulness | 1639 ms | $0.0010 |
| short_tactics_rating_beginner_0014 | gemini | 50% | exactMove, reasonFaithfulness | 3053 ms | $0.0019 |
| short_tactics_rating_beginner_0003 | gemini | 50% | exactMove, reasonFaithfulness | 1798 ms | $0.0009 |
| short_tactics_rating_beginner_0094 | gemini | 75% | reasonFaithfulness | 1811 ms | $0.0011 |
| short_tactics_rating_beginner_0035 | gemini | 50% | exactMove, reasonFaithfulness | 1614 ms | $0.0009 |
| short_tactics_rating_intermediate_0031 | gemini | 75% | reasonFaithfulness | 2884 ms | $0.0019 |
| short_tactics_rating_intermediate_0028 | gemini | 75% | reasonFaithfulness | 2877 ms | $0.0018 |
| short_tactics_rating_intermediate_0017 | gemini | 50% | exactMove, reasonFaithfulness | 1770 ms | $0.0011 |
| short_tactics_rating_intermediate_0094 | gemini | 75% | exactMove | 1955 ms | $0.0012 |
| short_tactics_rating_intermediate_0013 | gemini | 75% | reasonFaithfulness | 2004 ms | $0.0011 |
| short_tactics_rating_advanced_0086 | gemini | 50% | exactMove, reasonFaithfulness | 2472 ms | $0.0017 |
| short_tactics_rating_advanced_0094 | gemini | 50% | exactMove, reasonFaithfulness | 2224 ms | $0.0011 |
| short_tactics_rating_advanced_0069 | gemini | 75% | reasonFaithfulness | 1838 ms | $0.0010 |
| short_tactics_rating_advanced_0011 | gemini | 75% | reasonFaithfulness | 2247 ms | $0.0011 |
| short_tactics_rating_advanced_0075 | gemini | 50% | exactMove, reasonFaithfulness | 2234 ms | $0.0013 |
| short_tactics_rating_expert_0054 | gemini | 50% | exactMove, reasonFaithfulness | 2343 ms | $0.0016 |
| short_tactics_rating_expert_0004 | gemini | 50% | exactMove, reasonFaithfulness | 2034 ms | $0.0013 |
| short_tactics_rating_expert_0003 | gemini | 25% | exactMove, reasonFaithfulness, readability | 910 ms | $0.0005 |
| short_tactics_rating_expert_0011 | gemini | 75% | reasonFaithfulness | 2084 ms | $0.0014 |
| short_tactics_rating_expert_0027 | gemini | 100% | — | 1793 ms | $0.0012 |
| position_judgement_advantage_0029 | gemini | 67% | readability | 1589 ms | $0.0009 |
| position_judgement_advantage_0064 | gemini | 67% | evalBand | 1604 ms | $0.0009 |
| position_judgement_advantage_0077 | gemini | 33% | evalBand, readability | 1255 ms | $0.0008 |
| position_judgement_advantage_0003 | gemini | 100% | — | 1690 ms | $0.0009 |
| position_judgement_disadvantage_0071 | gemini | 33% | evalBand, readability | 1080 ms | $0.0006 |
| position_judgement_disadvantage_0025 | gemini | 33% | evalBand, readability | 1446 ms | $0.0009 |
| position_judgement_disadvantage_0091 | gemini | 67% | evalBand | 1570 ms | $0.0009 |
| position_judgement_disadvantage_0083 | gemini | 33% | evalBand, readability | 1076 ms | $0.0006 |
| position_judgement_losing_0089 | gemini | 67% | evalBand | 1334 ms | $0.0008 |
| position_judgement_losing_0069 | gemini | 67% | evalBand | 1803 ms | $0.0011 |
| position_judgement_losing_0053 | gemini | 33% | evalBand, readability | 1236 ms | $0.0006 |
| position_judgement_losing_0028 | gemini | 67% | evalBand | 1502 ms | $0.0009 |
| position_judgement_neutral_0057 | gemini | 100% | — | 1546 ms | $0.0009 |
| position_judgement_neutral_0075 | gemini | 33% | evalBand, readability | 1280 ms | $0.0006 |
| position_judgement_neutral_0035 | gemini | 33% | evalBand, readability | 1225 ms | $0.0007 |
| position_judgement_neutral_0000 | gemini | 67% | readability | 1156 ms | $0.0006 |
| position_judgement_winning_0097 | gemini | 67% | readability | 1268 ms | $0.0006 |
| position_judgement_winning_0020 | gemini | 33% | evalBand, readability | 1283 ms | $0.0009 |
| position_judgement_winning_0089 | gemini | 67% | evalBand | 1590 ms | $0.0011 |
| position_judgement_winning_0054 | gemini | 67% | evalBand | 1276 ms | $0.0008 |

**Overall rule pass rate: 59%**

## Per-provider summary

| Provider | Cases | Errors | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|---|
| gemini | 40 | 0 | 59% | 1734 ms | $0.0010 | 2026-12-23 |
