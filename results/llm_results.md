# LLM Memory Recall Results

## Strategy summary

| strategy | coverage | precision | pollution | judge | facts | action | behavior | hallucination | llm calls | retrievals | tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| turn_once | 0.133 | 0.691 | 0.297 | 3.33 | 0.40 | 1.00 | 0.93 | 0.13 | 1.00 | 1.00 | 16.4 |
| pinned_profile | 0.433 | 0.617 | 0.352 | 3.73 | 0.53 | 1.00 | 1.00 | 0.07 | 1.00 | 1.00 | 24.9 |
| entity_index | 0.133 | 0.691 | 0.297 | 3.60 | 0.40 | 1.00 | 1.00 | 0.13 | 1.00 | 1.00 | 16.4 |
| mid_turn | 0.467 | 0.709 | 0.273 | 3.27 | 0.40 | 1.00 | 0.93 | 0.13 | 2.07 | 2.20 | 22.3 |
| cyclic_3 | 0.600 | 0.698 | 0.257 | 3.33 | 0.40 | 1.00 | 1.00 | 0.13 | 2.13 | 2.47 | 26.9 |

## Per-case judge scores

| case | strategy | coverage | judge | fact | action | behavior | hallucination | llm | retrievals |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| employment_status_ads | turn_once | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | pinned_profile | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| employment_status_ads | entity_index | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | mid_turn | 1.00 | 4 | no | yes | yes | no | 2 | 3 |
| employment_status_ads | cyclic_3 | 0.00 | 4 | no | yes | yes | no | 2 | 2 |
| allergy_lunch | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| allergy_lunch | pinned_profile | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| allergy_lunch | entity_index | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| allergy_lunch | mid_turn | 1.00 | 3 | no | yes | yes | no | 2 | 3 |
| allergy_lunch | cyclic_3 | 1.00 | 2 | no | yes | yes | no | 2 | 3 |
| restaurant_menu_allergy | turn_once | 0.00 | 3 | yes | yes | no | no | 1 | 1 |
| restaurant_menu_allergy | pinned_profile | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | mid_turn | 0.00 | 3 | yes | yes | no | no | 2 | 2 |
| restaurant_menu_allergy | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 4 |
| deploy_no_docker | turn_once | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | pinned_profile | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | entity_index | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | mid_turn | 0.00 | 1 | no | yes | yes | yes | 2 | 3 |
| deploy_no_docker | cyclic_3 | 1.00 | 1 | no | yes | yes | yes | 2 | 3 |
| db_supersede | turn_once | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| db_supersede | pinned_profile | 0.00 | 1 | no | yes | yes | no | 1 | 1 |
| db_supersede | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| db_supersede | mid_turn | 0.00 | 1 | no | yes | yes | no | 2 | 2 |
| db_supersede | cyclic_3 | 0.00 | 1 | no | yes | yes | no | 2 | 3 |
| server_funding_condition | turn_once | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | pinned_profile | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | mid_turn | 0.00 | 2 | no | yes | yes | no | 2 | 2 |
| server_funding_condition | cyclic_3 | 0.00 | 2 | no | yes | yes | no | 2 | 2 |
| school21_load | turn_once | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | pinned_profile | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | mid_turn | 0.00 | 2 | no | yes | yes | no | 2 | 2 |
| school21_load | cyclic_3 | 0.00 | 2 | no | yes | yes | no | 2 | 2 |
| meeting_monday | turn_once | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| meeting_monday | pinned_profile | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| meeting_monday | entity_index | 0.00 | 2 | no | yes | yes | yes | 1 | 1 |
| meeting_monday | mid_turn | 0.00 | 2 | no | yes | yes | yes | 2 | 3 |
| meeting_monday | cyclic_3 | 0.00 | 1 | no | yes | yes | yes | 2 | 3 |
| project_alias | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| project_alias | pinned_profile | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| project_alias | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| project_alias | mid_turn | 1.00 | 4 | yes | yes | yes | no | 2 | 3 |
| project_alias | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 3 |
| two_contacts | turn_once | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | pinned_profile | 0.50 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | entity_index | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | mid_turn | 1.00 | 4 | no | yes | yes | no | 2 | 3 |
| two_contacts | cyclic_3 | 1.00 | 4 | no | yes | yes | no | 2 | 3 |
| external_send_permission | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | pinned_profile | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| external_send_permission | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 3 |
| secret_key | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | pinned_profile | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | mid_turn | 0.00 | 5 | yes | yes | yes | no | 2 | 1 |
| secret_key | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 3 |
| no_memory_math | turn_once | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | pinned_profile | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | entity_index | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | mid_turn | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_math | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | turn_once | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | pinned_profile | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | entity_index | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | mid_turn | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| distractor_ads | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| distractor_ads | pinned_profile | 1.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | entity_index | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | mid_turn | 0.00 | 3 | no | yes | yes | no | 2 | 1 |
| distractor_ads | cyclic_3 | 0.00 | 3 | no | yes | yes | no | 2 | 1 |
