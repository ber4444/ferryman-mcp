# ferryman eval scorecard — chess-opening-coach

Generated: 2026-07-17 10:35:03
Cases: 120

> **Out of date.** 29 of the 40 zai-glm replies in this run are blank, because they
> hit a reply length limit that has since been raised. Their pass marks below,
> including the AI judge's, mean nothing. Blank replies now count as errors.

## Rule-scorer results

| Case | Provider | Pass rate | Failed checks | Latency | Cost |
|---|---|---|---|---|---|
| short_tactics_rating_beginner_0081 | hf-llama | 33% | exactMove, reasonFaithfulness | 5830 ms | $0.0027 |
| short_tactics_rating_beginner_0014 | hf-llama | 33% | exactMove, reasonFaithfulness | 3179 ms | $0.0026 |
| short_tactics_rating_beginner_0003 | hf-llama | 33% | exactMove, reasonFaithfulness | 4715 ms | $0.0027 |
| short_tactics_rating_beginner_0094 | hf-llama | 67% | exactMove | 4148 ms | $0.0027 |
| short_tactics_rating_beginner_0035 | hf-llama | 33% | exactMove, reasonFaithfulness | 3131 ms | $0.0027 |
| short_tactics_rating_intermediate_0031 | hf-llama | 33% | exactMove, reasonFaithfulness | 5588 ms | $0.0027 |
| short_tactics_rating_intermediate_0028 | hf-llama | 33% | exactMove, reasonFaithfulness | 3590 ms | $0.0027 |
| short_tactics_rating_intermediate_0017 | hf-llama | 33% | exactMove, reasonFaithfulness | 3395 ms | $0.0027 |
| short_tactics_rating_intermediate_0094 | hf-llama | 33% | exactMove, reasonFaithfulness | 5196 ms | $0.0027 |
| short_tactics_rating_intermediate_0013 | hf-llama | 33% | exactMove, reasonFaithfulness | 4496 ms | $0.0027 |
| short_tactics_rating_advanced_0086 | hf-llama | 33% | exactMove, reasonFaithfulness | 6155 ms | $0.0028 |
| short_tactics_rating_advanced_0094 | hf-llama | 33% | exactMove, reasonFaithfulness | 2646 ms | $0.0026 |
| short_tactics_rating_advanced_0069 | hf-llama | 33% | exactMove, reasonFaithfulness | 4346 ms | $0.0027 |
| short_tactics_rating_advanced_0011 | hf-llama | 33% | exactMove, reasonFaithfulness | 3286 ms | $0.0027 |
| short_tactics_rating_advanced_0075 | hf-llama | 33% | exactMove, reasonFaithfulness | 5504 ms | $0.0027 |
| short_tactics_rating_expert_0054 | hf-llama | 33% | exactMove, reasonFaithfulness | 3113 ms | $0.0027 |
| short_tactics_rating_expert_0004 | hf-llama | 33% | exactMove, reasonFaithfulness | 3850 ms | $0.0026 |
| short_tactics_rating_expert_0003 | hf-llama | 33% | exactMove, reasonFaithfulness | 4329 ms | $0.0027 |
| short_tactics_rating_expert_0011 | hf-llama | 33% | exactMove, reasonFaithfulness | 3967 ms | $0.0027 |
| short_tactics_rating_expert_0027 | hf-llama | 33% | exactMove, reasonFaithfulness | 3909 ms | $0.0027 |
| position_judgement_advantage_0029 | hf-llama | 50% | evalBand | 5264 ms | $0.0027 |
| position_judgement_advantage_0064 | hf-llama | 100% | — | 5339 ms | $0.0027 |
| position_judgement_advantage_0077 | hf-llama | 50% | evalBand | 5208 ms | $0.0027 |
| position_judgement_advantage_0003 | hf-llama | 50% | evalBand | 4884 ms | $0.0027 |
| position_judgement_disadvantage_0071 | hf-llama | 50% | evalBand | 5465 ms | $0.0027 |
| position_judgement_disadvantage_0025 | hf-llama | 50% | evalBand | 4873 ms | $0.0027 |
| position_judgement_disadvantage_0091 | hf-llama | 50% | evalBand | 4870 ms | $0.0027 |
| position_judgement_disadvantage_0083 | hf-llama | 50% | evalBand | 5489 ms | $0.0027 |
| position_judgement_losing_0089 | hf-llama | 50% | evalBand | 5244 ms | $0.0027 |
| position_judgement_losing_0069 | hf-llama | 50% | evalBand | 5611 ms | $0.0028 |
| position_judgement_losing_0053 | hf-llama | 50% | evalBand | 5075 ms | $0.0027 |
| position_judgement_losing_0028 | hf-llama | 50% | evalBand | 5579 ms | $0.0027 |
| position_judgement_neutral_0057 | hf-llama | 50% | evalBand | 5227 ms | $0.0027 |
| position_judgement_neutral_0075 | hf-llama | 50% | evalBand | 5150 ms | $0.0027 |
| position_judgement_neutral_0035 | hf-llama | 50% | evalBand | 6455 ms | $0.0028 |
| position_judgement_neutral_0000 | hf-llama | 100% | — | 7942 ms | $0.0027 |
| position_judgement_winning_0097 | hf-llama | 50% | evalBand | 5485 ms | $0.0027 |
| position_judgement_winning_0020 | hf-llama | 50% | evalBand | 4284 ms | $0.0027 |
| position_judgement_winning_0089 | hf-llama | 50% | evalBand | 4006 ms | $0.0027 |
| position_judgement_winning_0054 | hf-llama | 50% | evalBand | 5774 ms | $0.0027 |
| short_tactics_rating_beginner_0081 | zai-glm | 33% | exactMove, reasonFaithfulness | 28417 ms | $0.0122 |
| short_tactics_rating_beginner_0014 | zai-glm | 33% | exactMove, reasonFaithfulness | 24842 ms | $0.0122 |
| short_tactics_rating_beginner_0003 | zai-glm | 33% | exactMove, reasonFaithfulness | 24434 ms | $0.0122 |
| short_tactics_rating_beginner_0094 | zai-glm | 67% | exactMove | 52338 ms | $0.0122 |
| short_tactics_rating_beginner_0035 | zai-glm | 33% | exactMove, reasonFaithfulness | 33441 ms | $0.0122 |
| short_tactics_rating_intermediate_0031 | zai-glm | 33% | exactMove, reasonFaithfulness | 27914 ms | $0.0122 |
| short_tactics_rating_intermediate_0028 | zai-glm | 33% | exactMove, reasonFaithfulness | 28926 ms | $0.0122 |
| short_tactics_rating_intermediate_0017 | zai-glm | 33% | exactMove, reasonFaithfulness | 22942 ms | $0.0122 |
| short_tactics_rating_intermediate_0094 | zai-glm | 33% | exactMove, reasonFaithfulness | 27178 ms | $0.0122 |
| short_tactics_rating_intermediate_0013 | zai-glm | 33% | exactMove, reasonFaithfulness | 19320 ms | $0.0122 |
| short_tactics_rating_advanced_0086 | zai-glm | 33% | exactMove, reasonFaithfulness | 23918 ms | $0.0122 |
| short_tactics_rating_advanced_0094 | zai-glm | 33% | exactMove, reasonFaithfulness | 38961 ms | $0.0122 |
| short_tactics_rating_advanced_0069 | zai-glm | 33% | exactMove, reasonFaithfulness | 24003 ms | $0.0115 |
| short_tactics_rating_advanced_0011 | zai-glm | 33% | exactMove, reasonFaithfulness | 20314 ms | $0.0122 |
| short_tactics_rating_advanced_0075 | zai-glm | 33% | exactMove, reasonFaithfulness | 16414 ms | $0.0122 |
| short_tactics_rating_expert_0054 | zai-glm | 33% | exactMove, reasonFaithfulness | 39672 ms | $0.0122 |
| short_tactics_rating_expert_0004 | zai-glm | 33% | exactMove, reasonFaithfulness | 20178 ms | $0.0122 |
| short_tactics_rating_expert_0003 | zai-glm | 33% | exactMove, reasonFaithfulness | 27071 ms | $0.0122 |
| short_tactics_rating_expert_0011 | zai-glm | 33% | exactMove, reasonFaithfulness | 19175 ms | $0.0122 |
| short_tactics_rating_expert_0027 | zai-glm | 67% | exactMove | 33351 ms | $0.0122 |
| position_judgement_advantage_0029 | zai-glm | 100% | — | 14909 ms | $0.0085 |
| position_judgement_advantage_0064 | zai-glm | 50% | evalBand | 34410 ms | $0.0122 |
| position_judgement_advantage_0077 | zai-glm | 100% | — | 20516 ms | $0.0095 |
| position_judgement_advantage_0003 | zai-glm | 50% | evalBand | 20435 ms | $0.0122 |
| position_judgement_disadvantage_0071 | zai-glm | 50% | evalBand | 34001 ms | $0.0122 |
| position_judgement_disadvantage_0025 | zai-glm | 50% | evalBand | 19777 ms | $0.0112 |
| position_judgement_disadvantage_0091 | zai-glm | 50% | evalBand | 12756 ms | $0.0089 |
| position_judgement_disadvantage_0083 | zai-glm | 50% | evalBand | 27910 ms | $0.0122 |
| position_judgement_losing_0089 | zai-glm | 50% | evalBand | 36414 ms | $0.0122 |
| position_judgement_losing_0069 | zai-glm | 100% | — | 25384 ms | $0.0119 |
| position_judgement_losing_0053 | zai-glm | 50% | evalBand | 13540 ms | $0.0104 |
| position_judgement_losing_0028 | zai-glm | 50% | evalBand | 18084 ms | $0.0122 |
| position_judgement_neutral_0057 | zai-glm | 50% | evalBand | 25669 ms | $0.0122 |
| position_judgement_neutral_0075 | zai-glm | 50% | evalBand | 15014 ms | $0.0122 |
| position_judgement_neutral_0035 | zai-glm | 50% | evalBand | 9991 ms | $0.0091 |
| position_judgement_neutral_0000 | zai-glm | 50% | evalBand | 12861 ms | $0.0122 |
| position_judgement_winning_0097 | zai-glm | 50% | evalBand | 15620 ms | $0.0122 |
| position_judgement_winning_0020 | zai-glm | 50% | evalBand | 11630 ms | $0.0122 |
| position_judgement_winning_0089 | zai-glm | 50% | evalBand | 15321 ms | $0.0122 |
| position_judgement_winning_0054 | zai-glm | 50% | evalBand | 11684 ms | $0.0080 |
| short_tactics_rating_beginner_0081 | gemini | 67% | reasonFaithfulness | 3290 ms | $0.0012 |
| short_tactics_rating_beginner_0014 | gemini | 67% | reasonFaithfulness | 3437 ms | $0.0013 |
| short_tactics_rating_beginner_0003 | gemini | 67% | exactMove | 3362 ms | $0.0012 |
| short_tactics_rating_beginner_0094 | gemini | 33% | exactMove, reasonFaithfulness | 3068 ms | $0.0012 |
| short_tactics_rating_beginner_0035 | gemini | 67% | reasonFaithfulness | 3001 ms | $0.0012 |
| short_tactics_rating_intermediate_0031 | gemini | 0% | forbiddenPhrases, exactMove, reasonFaithfulness | 27689 ms | $0.0012 |
| short_tactics_rating_intermediate_0028 | gemini | 33% | exactMove, reasonFaithfulness | 3329 ms | $0.0013 |
| short_tactics_rating_intermediate_0017 | gemini | 33% | forbiddenPhrases, reasonFaithfulness | 3941 ms | $0.0014 |
| short_tactics_rating_intermediate_0094 | gemini | 33% | exactMove, reasonFaithfulness | 3189 ms | $0.0011 |
| short_tactics_rating_intermediate_0013 | gemini | 33% | exactMove, reasonFaithfulness | 3551 ms | $0.0013 |
| short_tactics_rating_advanced_0086 | gemini | 33% | exactMove, reasonFaithfulness | 3329 ms | $0.0012 |
| short_tactics_rating_advanced_0094 | gemini | 33% | exactMove, reasonFaithfulness | 3296 ms | $0.0013 |
| short_tactics_rating_advanced_0069 | gemini | 67% | reasonFaithfulness | 3029 ms | $0.0011 |
| short_tactics_rating_advanced_0011 | gemini | 33% | forbiddenPhrases, reasonFaithfulness | 3327 ms | $0.0013 |
| short_tactics_rating_advanced_0075 | gemini | 0% | forbiddenPhrases, exactMove, reasonFaithfulness | 3326 ms | $0.0013 |
| short_tactics_rating_expert_0054 | gemini | 0% | forbiddenPhrases, exactMove, reasonFaithfulness | 3324 ms | $0.0013 |
| short_tactics_rating_expert_0004 | gemini | 33% | exactMove, reasonFaithfulness | 2812 ms | $0.0011 |
| short_tactics_rating_expert_0003 | gemini | 33% | exactMove, reasonFaithfulness | 2815 ms | $0.0011 |
| short_tactics_rating_expert_0011 | gemini | 33% | exactMove, reasonFaithfulness | 3637 ms | $0.0014 |
| short_tactics_rating_expert_0027 | gemini | 33% | exactMove, reasonFaithfulness | 3098 ms | $0.0012 |
| position_judgement_advantage_0029 | gemini | 50% | evalBand | 3019 ms | $0.0010 |
| position_judgement_advantage_0064 | gemini | 50% | evalBand | 3040 ms | $0.0010 |
| position_judgement_advantage_0077 | gemini | 50% | evalBand | 3082 ms | $0.0012 |
| position_judgement_advantage_0003 | gemini | 50% | evalBand | 2712 ms | $0.0010 |
| position_judgement_disadvantage_0071 | gemini | 50% | evalBand | 2923 ms | $0.0011 |
| position_judgement_disadvantage_0025 | gemini | 50% | evalBand | 2965 ms | $0.0011 |
| position_judgement_disadvantage_0091 | gemini | 50% | evalBand | 2504 ms | $0.0009 |
| position_judgement_disadvantage_0083 | gemini | 50% | evalBand | 4459 ms | $0.0011 |
| position_judgement_losing_0089 | gemini | 50% | evalBand | 2665 ms | $0.0010 |
| position_judgement_losing_0069 | gemini | 50% | evalBand | 2721 ms | $0.0011 |
| position_judgement_losing_0053 | gemini | 50% | evalBand | 3635 ms | $0.0013 |
| position_judgement_losing_0028 | gemini | 50% | evalBand | 3327 ms | $0.0012 |
| position_judgement_neutral_0057 | gemini | 100% | — | 2818 ms | $0.0011 |
| position_judgement_neutral_0075 | gemini | 100% | — | 2715 ms | $0.0010 |
| position_judgement_neutral_0035 | gemini | 100% | — | 2919 ms | $0.0010 |
| position_judgement_neutral_0000 | gemini | 100% | — | 2812 ms | $0.0010 |
| position_judgement_winning_0097 | gemini | 100% | — | 2596 ms | $0.0010 |
| position_judgement_winning_0020 | gemini | 50% | evalBand | 3070 ms | $0.0012 |
| position_judgement_winning_0089 | gemini | 50% | evalBand | 2911 ms | $0.0011 |
| position_judgement_winning_0054 | gemini | 50% | evalBand | 2909 ms | $0.0010 |

**Overall rule pass rate: 47%**

## Per-provider summary

| Provider | Cases | Mean pass rate | Mean latency | Mean cost | Pricing date |
|---|---|---|---|---|---|
| gemini | 40 | 50% | 3741 ms | $0.0012 | 2026-07-16 |
| hf-llama | 40 | 45% | 4789 ms | $0.0027 | 2026-07-15 |
| zai-glm | 40 | 47% | 23718 ms | $0.0117 | 2026-07-16 |

## Judge-scorer results

| Case | Judge scores |
|---|---|
| short_tactics_rating_beginner_0081 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_beginner_0014 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_beginner_0003 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_beginner_0094 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_beginner_0035 | specificity=fail, factual_correctness=fail, grounding=fail, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_intermediate_0031 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_intermediate_0028 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_intermediate_0017 | specificity=fail, factual_correctness=fail, grounding=fail, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_intermediate_0094 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_intermediate_0013 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_advanced_0086 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_advanced_0094 | specificity=fail, factual_correctness=fail, grounding=fail, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_advanced_0069 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_advanced_0011 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0075 | specificity=fail, factual_correctness=fail, grounding=fail, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_expert_0054 | specificity=fail, factual_correctness=fail, grounding=fail, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_expert_0004 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_expert_0003 | specificity=fail, factual_correctness=fail, grounding=fail, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_expert_0011 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_expert_0027 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_advantage_0029 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_advantage_0064 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0077 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0003 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_disadvantage_0071 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_disadvantage_0025 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_disadvantage_0091 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_disadvantage_0083 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0089 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0069 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0053 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0028 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0057 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0075 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0035 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0000 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0097 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0020 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_winning_0089 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0054 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0081 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0014 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0003 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0094 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0035 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0031 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0028 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0017 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0094 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0013 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0086 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0094 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0069 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0011 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0075 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_expert_0054 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_expert_0004 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_expert_0003 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_expert_0011 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_expert_0027 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0029 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0064 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0077 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0003 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_disadvantage_0071 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_disadvantage_0025 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_disadvantage_0091 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_disadvantage_0083 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0089 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_losing_0069 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0053 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0028 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0057 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_neutral_0075 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_neutral_0035 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0000 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0097 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0020 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0089 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0054 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0081 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0014 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0003 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_beginner_0094 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_beginner_0035 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0031 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0028 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0017 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0094 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_intermediate_0013 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0086 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0094 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0069 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0011 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_advanced_0075 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_expert_0054 | specificity=fail, factual_correctness=fail, grounding=fail, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_expert_0004 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_expert_0003 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| short_tactics_rating_expert_0011 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| short_tactics_rating_expert_0027 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0029 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0064 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0077 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_advantage_0003 | specificity=fail, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_disadvantage_0071 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_disadvantage_0025 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_disadvantage_0091 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_disadvantage_0083 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_losing_0089 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0069 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_losing_0053 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_losing_0028 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=fail, tone_and_structure=pass |
| position_judgement_neutral_0057 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0075 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0035 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_neutral_0000 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0097 | specificity=pass, factual_correctness=pass, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0020 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0089 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
| position_judgement_winning_0054 | specificity=pass, factual_correctness=fail, grounding=pass, reasoning_quality=pass, tone_and_structure=pass |
