# ferryman eval scorecard — chess-opening-coach

Generated: 2026-12-23 18:58:36
Cases: 80

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 18627 ms | $0.0002 |
| short_tactics_rating_beginner_0014 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 14039 ms | $0.0002 |
| short_tactics_rating_beginner_0003 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 11179 ms | $0.0002 |
| short_tactics_rating_beginner_0094 | hf-llama | 50% | exactMove, readability | 7084 ms | $0.0002 |
| short_tactics_rating_beginner_0035 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 13024 ms | $0.0002 |
| short_tactics_rating_intermediate_0031 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 10847 ms | $0.0002 |
| short_tactics_rating_intermediate_0028 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 10978 ms | $0.0002 |
| short_tactics_rating_intermediate_0017 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 10337 ms | $0.0002 |
| short_tactics_rating_intermediate_0094 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 6614 ms | $0.0001 |
| short_tactics_rating_intermediate_0013 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 5321 ms | $0.0002 |
| short_tactics_rating_advanced_0086 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 15362 ms | $0.0002 |
| short_tactics_rating_advanced_0094 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 13334 ms | $0.0002 |
| short_tactics_rating_advanced_0069 | hf-llama | 50% | exactMove, reasonFaithfulness | 5636 ms | $0.0001 |
| short_tactics_rating_advanced_0011 | hf-llama | 50% | exactMove, reasonFaithfulness | 4466 ms | $0.0001 |
| short_tactics_rating_advanced_0075 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 7065 ms | $0.0002 |
| short_tactics_rating_expert_0054 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 6722 ms | $0.0002 |
| short_tactics_rating_expert_0004 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 9083 ms | $0.0002 |
| short_tactics_rating_expert_0003 | hf-llama | 50% | exactMove, reasonFaithfulness | 4142 ms | $0.0001 |
| short_tactics_rating_expert_0011 | hf-llama | 25% | exactMove, reasonFaithfulness, readability | 18844 ms | $0.0002 |
| short_tactics_rating_expert_0027 | hf-llama | 50% | exactMove, readability | 16429 ms | $0.0002 |
| position_judgement_advantage_0029 | hf-llama | 33% | evalBand, readability | 21098 ms | $0.0002 |
| position_judgement_advantage_0064 | hf-llama | 33% | evalBand, readability | 16595 ms | $0.0001 |
| position_judgement_advantage_0077 | hf-llama | 33% | evalBand, readability | 16399 ms | $0.0002 |
| position_judgement_advantage_0003 | hf-llama | 67% | readability | 8329 ms | $0.0002 |
| position_judgement_disadvantage_0071 | hf-llama | 33% | evalBand, readability | 8233 ms | $0.0002 |
| position_judgement_disadvantage_0025 | hf-llama | 33% | evalBand, readability | 8764 ms | $0.0002 |
| position_judgement_disadvantage_0091 | hf-llama | 33% | evalBand, readability | 5699 ms | $0.0001 |
| position_judgement_disadvantage_0083 | hf-llama | 33% | evalBand, readability | 12348 ms | $0.0002 |
| position_judgement_losing_0089 | hf-llama | 33% | evalBand, readability | 5201 ms | $0.0002 |
| position_judgement_losing_0069 | hf-llama | 33% | evalBand, readability | 5645 ms | $0.0002 |
| position_judgement_losing_0053 | hf-llama | 33% | evalBand, readability | 4049 ms | $0.0001 |
| position_judgement_losing_0028 | hf-llama | 33% | evalBand, readability | 10414 ms | $0.0002 |
| position_judgement_neutral_0057 | hf-llama | 33% | evalBand, readability | 6610 ms | $0.0001 |
| position_judgement_neutral_0075 | hf-llama | 33% | evalBand, readability | 7743 ms | $0.0002 |
| position_judgement_neutral_0035 | hf-llama | 67% | readability | 9045 ms | $0.0002 |
| position_judgement_neutral_0000 | hf-llama | 33% | evalBand, readability | 3927 ms | $0.0001 |
| position_judgement_winning_0097 | hf-llama | 33% | evalBand, readability | 6491 ms | $0.0001 |
| position_judgement_winning_0020 | hf-llama | 33% | evalBand, readability | 8470 ms | $0.0002 |
| position_judgement_winning_0089 | hf-llama | 33% | evalBand, readability | 2891 ms | $0.0001 |
| position_judgement_winning_0054 | hf-llama | 33% | evalBand, readability | 4888 ms | $0.0001 |
| short_tactics_rating_beginner_0081 | gemini | 50% | exactMove, reasonFaithfulness | 1622 ms | $0.0007 |
| short_tactics_rating_beginner_0014 | gemini | 75% | reasonFaithfulness | 2024 ms | $0.0007 |
| short_tactics_rating_beginner_0003 | gemini | 25% | forbiddenPhrases, exactMove, reasonFaithfulness | 1570 ms | $0.0006 |
| short_tactics_rating_beginner_0094 | gemini | 25% | exactMove, reasonFaithfulness, readability | 1554 ms | $0.0006 |
| short_tactics_rating_beginner_0035 | gemini | 75% | reasonFaithfulness | 1344 ms | $0.0006 |
| short_tactics_rating_intermediate_0031 | gemini | 0% | forbiddenPhrases, exactMove, reasonFaithfulness, readability | 1440 ms | $0.0006 |
| short_tactics_rating_intermediate_0028 | gemini | 75% | readability | 1535 ms | $0.0006 |
| short_tactics_rating_intermediate_0017 | gemini | 25% | forbiddenPhrases, exactMove, reasonFaithfulness | 1744 ms | $0.0007 |
| short_tactics_rating_intermediate_0094 | gemini | 25% | exactMove, reasonFaithfulness, readability | 1582 ms | $0.0006 |
| short_tactics_rating_intermediate_0013 | gemini | 50% | exactMove, reasonFaithfulness | 1618 ms | $0.0006 |
| short_tactics_rating_advanced_0086 | gemini | 25% | exactMove, reasonFaithfulness, readability | 1342 ms | $0.0005 |
| short_tactics_rating_advanced_0094 | gemini | 50% | exactMove, reasonFaithfulness | 1574 ms | $0.0006 |
| short_tactics_rating_advanced_0069 | gemini | 50% | exactMove, reasonFaithfulness | 1591 ms | $0.0006 |
| short_tactics_rating_advanced_0011 | gemini | 25% | exactMove, reasonFaithfulness, readability | 1811 ms | $0.0007 |
| short_tactics_rating_advanced_0075 | gemini | 50% | exactMove, reasonFaithfulness | 1958 ms | $0.0008 |
| short_tactics_rating_expert_0054 | gemini | 50% | exactMove, reasonFaithfulness | 2185 ms | $0.0008 |
| short_tactics_rating_expert_0004 | gemini | 50% | exactMove, reasonFaithfulness | 1841 ms | $0.0007 |
| short_tactics_rating_expert_0003 | gemini | 50% | exactMove, reasonFaithfulness | 1466 ms | $0.0006 |
| short_tactics_rating_expert_0011 | gemini | 25% | exactMove, reasonFaithfulness, readability | 1378 ms | $0.0006 |
| short_tactics_rating_expert_0027 | gemini | 75% | exactMove | 1409 ms | $0.0006 |
| position_judgement_advantage_0029 | gemini | 33% | evalBand, readability | 1383 ms | $0.0005 |
| position_judgement_advantage_0064 | gemini | 33% | evalBand, readability | 1647 ms | $0.0005 |
| position_judgement_advantage_0077 | gemini | 67% | evalBand | 1557 ms | $0.0007 |
| position_judgement_advantage_0003 | gemini | 33% | evalBand, readability | 1508 ms | $0.0006 |
| position_judgement_disadvantage_0071 | gemini | 33% | evalBand, readability | 1218 ms | $0.0005 |
| position_judgement_disadvantage_0025 | gemini | 33% | evalBand, readability | 1373 ms | $0.0005 |
| position_judgement_disadvantage_0091 | gemini | 67% | evalBand | 1398 ms | $0.0006 |
| position_judgement_disadvantage_0083 | gemini | 67% | readability | 1359 ms | $0.0005 |
| position_judgement_losing_0089 | gemini | 33% | evalBand, readability | 1143 ms | $0.0006 |
| position_judgement_losing_0069 | gemini | 67% | evalBand | 1082 ms | $0.0005 |
| position_judgement_losing_0053 | gemini | 33% | evalBand, readability | 1337 ms | $0.0005 |
| position_judgement_losing_0028 | gemini | 33% | evalBand, readability | 1890 ms | $0.0005 |
| position_judgement_neutral_0057 | gemini | 67% | readability | 1238 ms | $0.0005 |
| position_judgement_neutral_0075 | gemini | 67% | evalBand | 2211 ms | $0.0006 |
| position_judgement_neutral_0035 | gemini | 33% | evalBand, readability | 1385 ms | $0.0005 |
| position_judgement_neutral_0000 | gemini | 67% | readability | 1469 ms | $0.0006 |
| position_judgement_winning_0097 | gemini | 67% | readability | 1318 ms | $0.0005 |
| position_judgement_winning_0020 | gemini | 33% | evalBand, readability | 2113 ms | $0.0005 |
| position_judgement_winning_0089 | gemini | 33% | evalBand, readability | 1389 ms | $0.0005 |
| position_judgement_winning_0054 | gemini | 33% | evalBand, readability | 1307 ms | $0.0005 |

**Overall rule pass rate: 40%**

## Per-provider summary

| Provider | Cases | Errors | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|---|
| gemini | 40 | 0 | 45% | 1547 ms | $0.0006 | 2026-12-23 |
| hf-llama | 40 | 0 | 34% | 9549 ms | $0.0002 | 2026-12-23 |
