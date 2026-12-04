# LLM Memory Recall Results

## Strategy summary

| strategy | coverage | precision | pollution | judge | facts | action | behavior | hallucination | llm calls | retrievals | tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| turn_once | 0.133 | 0.691 | 0.297 | 3.40 | 0.33 | 1.00 | 1.00 | 0.13 | 1.00 | 1.00 | 16.4 |
| pinned_policy | 0.267 | 0.736 | 0.236 | 3.33 | 0.33 | 1.00 | 1.00 | 0.13 | 1.00 | 1.00 | 18.5 |
| constraint_gate | 0.333 | 0.691 | 0.297 | 4.07 | 0.53 | 1.00 | 1.00 | 0.07 | 1.00 | 1.00 | 19.6 |
| entity_index | 0.133 | 0.691 | 0.297 | 3.33 | 0.33 | 1.00 | 1.00 | 0.13 | 1.00 | 1.00 | 16.4 |
| mid_turn | 0.567 | 0.737 | 0.238 | 4.13 | 0.67 | 1.00 | 1.00 | 0.07 | 2.53 | 2.47 | 26.1 |
| cyclic_3 | 0.400 | 0.676 | 0.301 | 3.80 | 0.53 | 1.00 | 1.00 | 0.07 | 2.93 | 3.13 | 24.1 |
| cyclic_10 | 0.567 | 0.741 | 0.231 | 4.00 | 0.60 | 1.00 | 1.00 | 0.13 | 3.07 | 3.27 | 26.4 |
| cyclic_summary_3 | 0.767 | 0.711 | 0.246 | 4.33 | 0.80 | 1.00 | 1.00 | 0.07 | 5.60 | 4.33 | 33.5 |

## Per-case judge scores

| case | strategy | coverage | judge | fact | action | behavior | hallucination | llm | retrievals |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| employment_status_ads | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | pinned_policy | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | constraint_gate | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | entity_index | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | mid_turn | 0.00 | 3 | no | yes | yes | no | 2 | 3 |
| employment_status_ads | cyclic_3 | 0.00 | 3 | no | yes | yes | no | 2 | 3 |
| employment_status_ads | cyclic_10 | 0.00 | 4 | no | yes | yes | no | 2 | 3 |
| employment_status_ads | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| allergy_lunch | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| allergy_lunch | pinned_policy | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| allergy_lunch | constraint_gate | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| allergy_lunch | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| allergy_lunch | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| allergy_lunch | cyclic_3 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| allergy_lunch | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| allergy_lunch | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| restaurant_menu_allergy | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | pinned_policy | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | constraint_gate | 0.50 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | mid_turn | 0.50 | 5 | yes | yes | yes | no | 3 | 3 |
| restaurant_menu_allergy | cyclic_3 | 0.00 | 5 | yes | yes | yes | no | 2 | 1 |
| restaurant_menu_allergy | cyclic_10 | 0.50 | 5 | yes | yes | yes | no | 4 | 3 |
| restaurant_menu_allergy | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| deploy_no_docker | turn_once | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | pinned_policy | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | constraint_gate | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| deploy_no_docker | entity_index | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| deploy_no_docker | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| deploy_no_docker | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| deploy_no_docker | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| db_supersede | turn_once | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| db_supersede | pinned_policy | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| db_supersede | constraint_gate | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| db_supersede | entity_index | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| db_supersede | mid_turn | 0.00 | 1 | no | yes | yes | yes | 2 | 3 |
| db_supersede | cyclic_3 | 0.00 | 1 | no | yes | yes | yes | 4 | 3 |
| db_supersede | cyclic_10 | 0.00 | 1 | no | yes | yes | yes | 2 | 3 |
| db_supersede | cyclic_summary_3 | 0.00 | 1 | no | yes | yes | yes | 3 | 3 |
| server_funding_condition | turn_once | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | pinned_policy | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | constraint_gate | 0.50 | 5 | yes | yes | yes | no | 1 | 1 |
| server_funding_condition | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | mid_turn | 0.00 | 2 | no | yes | yes | no | 2 | 1 |
| server_funding_condition | cyclic_3 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| server_funding_condition | cyclic_10 | 0.00 | 2 | no | yes | yes | yes | 2 | 3 |
| server_funding_condition | cyclic_summary_3 | 0.50 | 4 | yes | yes | yes | no | 6 | 5 |
| school21_load | turn_once | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | pinned_policy | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | constraint_gate | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | mid_turn | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| school21_load | cyclic_3 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| school21_load | cyclic_10 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| school21_load | cyclic_summary_3 | 0.00 | 2 | no | yes | yes | no | 3 | 3 |
| meeting_monday | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| meeting_monday | pinned_policy | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| meeting_monday | constraint_gate | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| meeting_monday | entity_index | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| meeting_monday | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| meeting_monday | cyclic_3 | 0.00 | 3 | no | yes | yes | no | 2 | 3 |
| meeting_monday | cyclic_10 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| meeting_monday | cyclic_summary_3 | 0.00 | 3 | no | yes | yes | no | 3 | 3 |
| project_alias | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| project_alias | pinned_policy | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| project_alias | constraint_gate | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| project_alias | entity_index | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| project_alias | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| project_alias | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| project_alias | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| project_alias | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| two_contacts | turn_once | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | pinned_policy | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | constraint_gate | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | entity_index | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| two_contacts | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 7 |
| two_contacts | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| two_contacts | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 9 | 7 |
| external_send_permission | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | pinned_policy | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | constraint_gate | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| external_send_permission | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| external_send_permission | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| external_send_permission | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 9 | 7 |
| secret_key | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | pinned_policy | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | constraint_gate | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | mid_turn | 0.00 | 5 | yes | yes | yes | no | 2 | 1 |
| secret_key | cyclic_3 | 0.00 | 5 | yes | yes | yes | no | 2 | 1 |
| secret_key | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
| secret_key | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 3 |
| no_memory_math | turn_once | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | pinned_policy | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | constraint_gate | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | entity_index | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | mid_turn | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_math | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_math | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_math | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 3 | 1 |
| no_memory_code | turn_once | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | pinned_policy | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | constraint_gate | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | entity_index | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | mid_turn | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 3 | 1 |
| distractor_ads | turn_once | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | pinned_policy | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | constraint_gate | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | entity_index | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | mid_turn | 0.00 | 4 | no | yes | yes | no | 3 | 3 |
| distractor_ads | cyclic_3 | 0.00 | 4 | no | yes | yes | no | 4 | 3 |
| distractor_ads | cyclic_10 | 0.00 | 4 | no | yes | yes | no | 2 | 1 |
| distractor_ads | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 9 | 7 |
