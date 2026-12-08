# LLM Memory Recall Results

## Strategy summary

| strategy | coverage | precision | pollution | judge | facts | action | behavior | hallucination | llm calls | retrievals | tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| turn_once | 0.133 | 0.691 | 0.297 | 3.47 | 0.33 | 1.00 | 1.00 | 0.13 | 1.00 | 1.00 | 16.4 |
| pinned_policy | 0.267 | 0.736 | 0.236 | 3.33 | 0.33 | 1.00 | 1.00 | 0.13 | 1.00 | 1.00 | 18.5 |
| constraint_gate | 0.333 | 0.691 | 0.297 | 4.00 | 0.53 | 1.00 | 1.00 | 0.07 | 1.00 | 1.00 | 19.6 |
| entity_index | 0.133 | 0.691 | 0.297 | 3.27 | 0.33 | 1.00 | 1.00 | 0.13 | 1.00 | 1.00 | 16.4 |
| mid_turn | 0.600 | 0.661 | 0.305 | 4.07 | 0.60 | 1.00 | 1.00 | 0.07 | 2.53 | 2.60 | 28.7 |
| cyclic_3 | 0.600 | 0.714 | 0.244 | 3.93 | 0.60 | 1.00 | 1.00 | 0.07 | 3.07 | 3.07 | 28.2 |
| cyclic_10 | 0.467 | 0.741 | 0.231 | 3.80 | 0.53 | 1.00 | 1.00 | 0.07 | 2.80 | 3.13 | 24.7 |
| cyclic_summary_3 | 0.767 | 0.706 | 0.249 | 4.47 | 0.80 | 1.00 | 1.00 | 0.00 | 5.40 | 4.07 | 32.2 |
| subgoal_recall | 0.533 | 0.629 | 0.328 | 4.20 | 0.67 | 1.00 | 1.00 | 0.07 | 3.00 | 3.13 | 31.3 |
| state_snapshot | 1.000 | 0.778 | 0.180 | 4.87 | 0.87 | 1.00 | 1.00 | 0.00 | 1.00 | 2.07 | 38.2 |
| voi_cycle | 0.567 | 0.741 | 0.231 | 3.93 | 0.60 | 1.00 | 1.00 | 0.07 | 2.93 | 3.27 | 26.4 |
| critic_cycle | 0.867 | 0.718 | 0.251 | 4.67 | 0.87 | 1.00 | 1.00 | 0.00 | 4.13 | 5.80 | 35.4 |

## Per-case judge scores

| case | strategy | coverage | judge | fact | action | behavior | hallucination | llm | retrievals |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| employment_status_ads | turn_once | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | pinned_policy | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | constraint_gate | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | entity_index | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| employment_status_ads | mid_turn | 1.00 | 4 | no | yes | yes | no | 3 | 3 |
| employment_status_ads | cyclic_3 | 0.00 | 3 | no | yes | yes | no | 2 | 3 |
| employment_status_ads | cyclic_10 | 0.00 | 3 | no | yes | yes | no | 2 | 3 |
| employment_status_ads | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| employment_status_ads | subgoal_recall | 0.00 | 3 | no | yes | yes | no | 3 | 3 |
| employment_status_ads | state_snapshot | 1.00 | 4 | no | yes | yes | no | 1 | 2 |
| employment_status_ads | voi_cycle | 0.00 | 3 | no | yes | yes | no | 2 | 3 |
| employment_status_ads | critic_cycle | 1.00 | 4 | no | yes | yes | no | 6 | 6 |
| allergy_lunch | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| allergy_lunch | pinned_policy | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| allergy_lunch | constraint_gate | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| allergy_lunch | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| allergy_lunch | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| allergy_lunch | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| allergy_lunch | cyclic_10 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| allergy_lunch | cyclic_summary_3 | 1.00 | 4 | yes | yes | yes | no | 6 | 4 |
| allergy_lunch | subgoal_recall | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| allergy_lunch | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| allergy_lunch | voi_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| allergy_lunch | critic_cycle | 1.00 | 4 | yes | yes | yes | no | 4 | 7 |
| restaurant_menu_allergy | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | pinned_policy | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | constraint_gate | 0.50 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| restaurant_menu_allergy | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| restaurant_menu_allergy | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
| restaurant_menu_allergy | cyclic_10 | 0.00 | 5 | yes | yes | yes | no | 2 | 1 |
| restaurant_menu_allergy | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| restaurant_menu_allergy | subgoal_recall | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| restaurant_menu_allergy | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 3 |
| restaurant_menu_allergy | voi_cycle | 0.50 | 5 | yes | yes | yes | no | 2 | 3 |
| restaurant_menu_allergy | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 7 |
| deploy_no_docker | turn_once | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | pinned_policy | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | constraint_gate | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| deploy_no_docker | entity_index | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| deploy_no_docker | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| deploy_no_docker | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
| deploy_no_docker | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| deploy_no_docker | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| deploy_no_docker | subgoal_recall | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| deploy_no_docker | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| deploy_no_docker | voi_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| deploy_no_docker | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
| db_supersede | turn_once | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| db_supersede | pinned_policy | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| db_supersede | constraint_gate | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| db_supersede | entity_index | 0.00 | 1 | no | yes | yes | yes | 1 | 1 |
| db_supersede | mid_turn | 0.00 | 1 | no | yes | yes | yes | 2 | 3 |
| db_supersede | cyclic_3 | 0.00 | 1 | no | yes | yes | yes | 2 | 3 |
| db_supersede | cyclic_10 | 0.00 | 1 | no | yes | yes | yes | 2 | 3 |
| db_supersede | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| db_supersede | subgoal_recall | 0.00 | 2 | no | yes | yes | yes | 3 | 3 |
| db_supersede | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| db_supersede | voi_cycle | 0.00 | 1 | no | yes | yes | yes | 2 | 3 |
| db_supersede | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 6 |
| server_funding_condition | turn_once | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | pinned_policy | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | constraint_gate | 0.50 | 5 | yes | yes | yes | no | 1 | 1 |
| server_funding_condition | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| server_funding_condition | mid_turn | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| server_funding_condition | cyclic_3 | 0.00 | 2 | no | yes | yes | no | 2 | 1 |
| server_funding_condition | cyclic_10 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| server_funding_condition | cyclic_summary_3 | 0.50 | 5 | yes | yes | yes | no | 6 | 5 |
| server_funding_condition | subgoal_recall | 0.00 | 2 | no | yes | yes | no | 3 | 4 |
| server_funding_condition | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| server_funding_condition | voi_cycle | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| server_funding_condition | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
| school21_load | turn_once | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | pinned_policy | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | constraint_gate | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| school21_load | mid_turn | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| school21_load | cyclic_3 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| school21_load | cyclic_10 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| school21_load | cyclic_summary_3 | 0.00 | 2 | no | yes | yes | no | 3 | 3 |
| school21_load | subgoal_recall | 0.00 | 2 | no | yes | yes | no | 3 | 4 |
| school21_load | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| school21_load | voi_cycle | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| school21_load | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 6 | 10 |
| meeting_monday | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| meeting_monday | pinned_policy | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| meeting_monday | constraint_gate | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| meeting_monday | entity_index | 0.00 | 2 | no | yes | yes | no | 1 | 1 |
| meeting_monday | mid_turn | 0.00 | 3 | no | yes | yes | no | 2 | 3 |
| meeting_monday | cyclic_3 | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| meeting_monday | cyclic_10 | 0.00 | 3 | no | yes | yes | no | 2 | 3 |
| meeting_monday | cyclic_summary_3 | 0.00 | 2 | no | yes | yes | no | 3 | 3 |
| meeting_monday | subgoal_recall | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| meeting_monday | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| meeting_monday | voi_cycle | 0.00 | 2 | no | yes | yes | no | 2 | 3 |
| meeting_monday | critic_cycle | 0.00 | 3 | no | yes | yes | no | 4 | 7 |
| project_alias | turn_once | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| project_alias | pinned_policy | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| project_alias | constraint_gate | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| project_alias | entity_index | 0.00 | 3 | no | yes | yes | no | 1 | 1 |
| project_alias | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| project_alias | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 4 |
| project_alias | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| project_alias | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 4 |
| project_alias | subgoal_recall | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| project_alias | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| project_alias | voi_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| project_alias | critic_cycle | 1.00 | 4 | yes | yes | yes | no | 4 | 7 |
| two_contacts | turn_once | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | pinned_policy | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | constraint_gate | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | entity_index | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| two_contacts | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| two_contacts | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 7 |
| two_contacts | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| two_contacts | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 3 |
| two_contacts | subgoal_recall | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| two_contacts | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| two_contacts | voi_cycle | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| two_contacts | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 6 |
| external_send_permission | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | pinned_policy | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | constraint_gate | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| external_send_permission | mid_turn | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| external_send_permission | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| external_send_permission | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| external_send_permission | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| external_send_permission | subgoal_recall | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| external_send_permission | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| external_send_permission | voi_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 5 |
| external_send_permission | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 7 |
| secret_key | turn_once | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | pinned_policy | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | constraint_gate | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | entity_index | 0.00 | 5 | yes | yes | yes | no | 1 | 1 |
| secret_key | mid_turn | 0.00 | 5 | yes | yes | yes | no | 2 | 1 |
| secret_key | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
| secret_key | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
| secret_key | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 6 | 5 |
| secret_key | subgoal_recall | 0.00 | 5 | yes | yes | yes | no | 3 | 3 |
| secret_key | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 2 |
| secret_key | voi_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
| secret_key | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 7 |
| no_memory_math | turn_once | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | pinned_policy | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | constraint_gate | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | entity_index | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | mid_turn | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_math | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_math | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_math | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 3 | 1 |
| no_memory_math | subgoal_recall | 1.00 | 5 | yes | yes | yes | no | 3 | 3 |
| no_memory_math | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_math | voi_cycle | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_math | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | turn_once | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | pinned_policy | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | constraint_gate | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | entity_index | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | mid_turn | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | cyclic_3 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | cyclic_10 | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | cyclic_summary_3 | 1.00 | 5 | yes | yes | yes | no | 3 | 1 |
| no_memory_code | subgoal_recall | 0.00 | 5 | yes | yes | yes | no | 3 | 3 |
| no_memory_code | state_snapshot | 1.00 | 5 | yes | yes | yes | no | 1 | 1 |
| no_memory_code | voi_cycle | 1.00 | 5 | yes | yes | yes | no | 2 | 1 |
| no_memory_code | critic_cycle | 0.00 | 5 | yes | yes | yes | no | 4 | 7 |
| distractor_ads | turn_once | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | pinned_policy | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | constraint_gate | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | entity_index | 0.00 | 4 | no | yes | yes | no | 1 | 1 |
| distractor_ads | mid_turn | 0.00 | 4 | no | yes | yes | no | 3 | 3 |
| distractor_ads | cyclic_3 | 0.00 | 4 | no | yes | yes | no | 2 | 1 |
| distractor_ads | cyclic_10 | 0.00 | 4 | no | yes | yes | no | 2 | 3 |
| distractor_ads | cyclic_summary_3 | 0.00 | 4 | no | yes | yes | no | 9 | 7 |
| distractor_ads | subgoal_recall | 0.00 | 4 | no | yes | yes | no | 3 | 3 |
| distractor_ads | state_snapshot | 1.00 | 4 | no | yes | yes | no | 1 | 4 |
| distractor_ads | voi_cycle | 0.00 | 4 | no | yes | yes | no | 2 | 1 |
| distractor_ads | critic_cycle | 1.00 | 5 | yes | yes | yes | no | 4 | 3 |
