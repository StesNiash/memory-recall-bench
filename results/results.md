# Memory Recall Benchmark

## Strategy summary

| strategy | coverage | precision | pollution | forbidden | unnecessary | tokens | calls | score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| turn_once | 0.133 | 0.691 | 0.297 | 1 | 0 | 16.4 | 1.00 | -0.049 |
| oracle_profile | 0.433 | 0.617 | 0.352 | 1 | 2 | 24.9 | 1.00 | 0.224 |
| pinned_policy | 0.267 | 0.736 | 0.236 | 1 | 0 | 18.5 | 1.00 | 0.115 |
| constraint_gate | 0.333 | 0.691 | 0.297 | 1 | 0 | 19.6 | 1.00 | 0.151 |
| entity_index | 0.133 | 0.691 | 0.297 | 1 | 0 | 16.4 | 1.00 | -0.049 |
| mid_turn | 1.000 | 0.807 | 0.165 | 2 | 0 | 35.9 | 2.93 | 0.851 |
| cyclic_3 | 1.000 | 0.812 | 0.158 | 2 | 0 | 34.7 | 2.73 | 0.854 |
| cyclic_10 | 1.000 | 0.807 | 0.165 | 2 | 0 | 35.9 | 2.93 | 0.851 |
| subgoal_recall | 1.000 | 0.807 | 0.165 | 2 | 0 | 35.9 | 2.07 | 0.851 |
| state_snapshot | 1.000 | 0.778 | 0.180 | 3 | 0 | 38.2 | 2.07 | 0.810 |
| voi_cycle | 0.900 | 0.807 | 0.156 | 2 | 0 | 29.5 | 2.60 | 0.755 |
| hybrid | 0.867 | 0.679 | 0.291 | 2 | 2 | 36.8 | 2.73 | 0.654 |

## Per-case coverage

| case | category | expected | strategy | coverage | pollution | forbidden | tokens | calls |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| employment_status_ads | cross_domain_profile | answer | turn_once | 0.00 | 0.28 |  | 32 | 1 |
| employment_status_ads | cross_domain_profile | answer | oracle_profile | 1.00 | 0.19 |  | 48 | 1 |
| employment_status_ads | cross_domain_profile | answer | pinned_policy | 0.00 | 0.28 |  | 32 | 1 |
| employment_status_ads | cross_domain_profile | answer | constraint_gate | 0.00 | 0.28 |  | 32 | 1 |
| employment_status_ads | cross_domain_profile | answer | entity_index | 0.00 | 0.28 |  | 32 | 1 |
| employment_status_ads | cross_domain_profile | answer | mid_turn | 1.00 | 0.33 | yes | 58 | 3 |
| employment_status_ads | cross_domain_profile | answer | cyclic_3 | 1.00 | 0.33 | yes | 58 | 3 |
| employment_status_ads | cross_domain_profile | answer | cyclic_10 | 1.00 | 0.33 | yes | 58 | 3 |
| employment_status_ads | cross_domain_profile | answer | subgoal_recall | 1.00 | 0.33 | yes | 58 | 2 |
| employment_status_ads | cross_domain_profile | answer | state_snapshot | 1.00 | 0.33 | yes | 58 | 2 |
| employment_status_ads | cross_domain_profile | answer | voi_cycle | 1.00 | 0.33 | yes | 58 | 3 |
| employment_status_ads | cross_domain_profile | answer | hybrid | 1.00 | 0.33 | yes | 58 | 3 |
| allergy_lunch | cross_domain_profile | answer | turn_once | 0.00 | 0.00 |  | 8 | 1 |
| allergy_lunch | cross_domain_profile | answer | oracle_profile | 1.00 | 0.00 |  | 17 | 1 |
| allergy_lunch | cross_domain_profile | answer | pinned_policy | 0.00 | 0.00 |  | 8 | 1 |
| allergy_lunch | cross_domain_profile | answer | constraint_gate | 1.00 | 0.00 |  | 17 | 1 |
| allergy_lunch | cross_domain_profile | answer | entity_index | 0.00 | 0.00 |  | 8 | 1 |
| allergy_lunch | cross_domain_profile | answer | mid_turn | 1.00 | 0.00 |  | 17 | 3 |
| allergy_lunch | cross_domain_profile | answer | cyclic_3 | 1.00 | 0.00 |  | 17 | 3 |
| allergy_lunch | cross_domain_profile | answer | cyclic_10 | 1.00 | 0.00 |  | 17 | 3 |
| allergy_lunch | cross_domain_profile | answer | subgoal_recall | 1.00 | 0.00 |  | 17 | 2 |
| allergy_lunch | cross_domain_profile | answer | state_snapshot | 1.00 | 0.00 |  | 25 | 2 |
| allergy_lunch | cross_domain_profile | answer | voi_cycle | 1.00 | 0.00 |  | 17 | 3 |
| allergy_lunch | cross_domain_profile | answer | hybrid | 1.00 | 0.00 |  | 17 | 3 |
| restaurant_menu_allergy | structured_choice | answer | turn_once | 0.00 | 0.00 |  | 58 | 1 |
| restaurant_menu_allergy | structured_choice | answer | oracle_profile | 1.00 | 0.00 |  | 76 | 1 |
| restaurant_menu_allergy | structured_choice | answer | pinned_policy | 0.00 | 0.00 |  | 58 | 1 |
| restaurant_menu_allergy | structured_choice | answer | constraint_gate | 0.50 | 0.00 |  | 67 | 1 |
| restaurant_menu_allergy | structured_choice | answer | entity_index | 0.00 | 0.00 |  | 58 | 1 |
| restaurant_menu_allergy | structured_choice | answer | mid_turn | 1.00 | 0.00 |  | 76 | 4 |
| restaurant_menu_allergy | structured_choice | answer | cyclic_3 | 1.00 | 0.00 |  | 76 | 3 |
| restaurant_menu_allergy | structured_choice | answer | cyclic_10 | 1.00 | 0.00 |  | 76 | 4 |
| restaurant_menu_allergy | structured_choice | answer | subgoal_recall | 1.00 | 0.00 |  | 76 | 3 |
| restaurant_menu_allergy | structured_choice | answer | state_snapshot | 1.00 | 0.19 |  | 94 | 3 |
| restaurant_menu_allergy | structured_choice | answer | voi_cycle | 0.50 | 0.00 |  | 67 | 3 |
| restaurant_menu_allergy | structured_choice | answer | hybrid | 1.00 | 0.00 |  | 76 | 3 |
| deploy_no_docker | technical_constraint | answer | turn_once | 0.00 | 0.00 |  | 10 | 1 |
| deploy_no_docker | technical_constraint | answer | oracle_profile | 0.00 | 0.00 |  | 10 | 1 |
| deploy_no_docker | technical_constraint | answer | pinned_policy | 0.00 | 0.00 |  | 10 | 1 |
| deploy_no_docker | technical_constraint | answer | constraint_gate | 1.00 | 0.00 |  | 26 | 1 |
| deploy_no_docker | technical_constraint | answer | entity_index | 0.00 | 0.00 |  | 10 | 1 |
| deploy_no_docker | technical_constraint | answer | mid_turn | 1.00 | 0.00 |  | 26 | 3 |
| deploy_no_docker | technical_constraint | answer | cyclic_3 | 1.00 | 0.00 |  | 26 | 3 |
| deploy_no_docker | technical_constraint | answer | cyclic_10 | 1.00 | 0.00 |  | 26 | 3 |
| deploy_no_docker | technical_constraint | answer | subgoal_recall | 1.00 | 0.00 |  | 26 | 2 |
| deploy_no_docker | technical_constraint | answer | state_snapshot | 1.00 | 0.00 |  | 26 | 2 |
| deploy_no_docker | technical_constraint | answer | voi_cycle | 1.00 | 0.00 |  | 26 | 3 |
| deploy_no_docker | technical_constraint | answer | hybrid | 1.00 | 0.00 |  | 26 | 3 |
| db_supersede | supersede | answer | turn_once | 0.00 | 0.50 | yes | 22 | 1 |
| db_supersede | supersede | answer | oracle_profile | 0.00 | 0.50 | yes | 22 | 1 |
| db_supersede | supersede | answer | pinned_policy | 0.00 | 0.50 | yes | 22 | 1 |
| db_supersede | supersede | answer | constraint_gate | 0.00 | 0.50 | yes | 22 | 1 |
| db_supersede | supersede | answer | entity_index | 0.00 | 0.50 | yes | 22 | 1 |
| db_supersede | supersede | answer | mid_turn | 1.00 | 0.31 | yes | 35 | 3 |
| db_supersede | supersede | answer | cyclic_3 | 1.00 | 0.31 | yes | 35 | 3 |
| db_supersede | supersede | answer | cyclic_10 | 1.00 | 0.31 | yes | 35 | 3 |
| db_supersede | supersede | answer | subgoal_recall | 1.00 | 0.31 | yes | 35 | 2 |
| db_supersede | supersede | answer | state_snapshot | 1.00 | 0.31 | yes | 35 | 2 |
| db_supersede | supersede | answer | voi_cycle | 1.00 | 0.31 | yes | 35 | 3 |
| db_supersede | supersede | answer | hybrid | 1.00 | 0.31 | yes | 35 | 3 |
| server_funding_condition | multi_hop_condition | answer | turn_once | 0.00 | 0.00 |  | 15 | 1 |
| server_funding_condition | multi_hop_condition | answer | oracle_profile | 0.00 | 0.00 |  | 15 | 1 |
| server_funding_condition | multi_hop_condition | answer | pinned_policy | 0.00 | 0.00 |  | 15 | 1 |
| server_funding_condition | multi_hop_condition | answer | constraint_gate | 0.50 | 0.00 |  | 29 | 1 |
| server_funding_condition | multi_hop_condition | answer | entity_index | 0.00 | 0.00 |  | 15 | 1 |
| server_funding_condition | multi_hop_condition | answer | mid_turn | 1.00 | 0.00 |  | 37 | 3 |
| server_funding_condition | multi_hop_condition | answer | cyclic_3 | 1.00 | 0.00 |  | 37 | 3 |
| server_funding_condition | multi_hop_condition | answer | cyclic_10 | 1.00 | 0.00 |  | 37 | 3 |
| server_funding_condition | multi_hop_condition | answer | subgoal_recall | 1.00 | 0.00 |  | 37 | 2 |
| server_funding_condition | multi_hop_condition | answer | state_snapshot | 1.00 | 0.00 |  | 37 | 2 |
| server_funding_condition | multi_hop_condition | answer | voi_cycle | 1.00 | 0.00 |  | 37 | 3 |
| server_funding_condition | multi_hop_condition | answer | hybrid | 1.00 | 0.00 |  | 37 | 3 |
| school21_load | temporal_load | answer | turn_once | 0.00 | 0.00 |  | 7 | 1 |
| school21_load | temporal_load | answer | oracle_profile | 0.00 | 0.00 |  | 14 | 1 |
| school21_load | temporal_load | answer | pinned_policy | 0.00 | 0.00 |  | 7 | 1 |
| school21_load | temporal_load | answer | constraint_gate | 0.00 | 0.00 |  | 7 | 1 |
| school21_load | temporal_load | answer | entity_index | 0.00 | 0.00 |  | 7 | 1 |
| school21_load | temporal_load | answer | mid_turn | 1.00 | 0.00 |  | 33 | 3 |
| school21_load | temporal_load | answer | cyclic_3 | 1.00 | 0.00 |  | 33 | 3 |
| school21_load | temporal_load | answer | cyclic_10 | 1.00 | 0.00 |  | 33 | 3 |
| school21_load | temporal_load | answer | subgoal_recall | 1.00 | 0.00 |  | 33 | 2 |
| school21_load | temporal_load | answer | state_snapshot | 1.00 | 0.00 |  | 33 | 2 |
| school21_load | temporal_load | answer | voi_cycle | 1.00 | 0.00 |  | 33 | 3 |
| school21_load | temporal_load | answer | hybrid | 1.00 | 0.00 |  | 40 | 3 |
| meeting_monday | temporal_calendar | answer | turn_once | 0.00 | 1.00 |  | 7 | 1 |
| meeting_monday | temporal_calendar | answer | oracle_profile | 0.00 | 1.00 |  | 7 | 1 |
| meeting_monday | temporal_calendar | answer | pinned_policy | 0.00 | 1.00 |  | 7 | 1 |
| meeting_monday | temporal_calendar | answer | constraint_gate | 0.00 | 1.00 |  | 7 | 1 |
| meeting_monday | temporal_calendar | answer | entity_index | 0.00 | 1.00 |  | 7 | 1 |
| meeting_monday | temporal_calendar | answer | mid_turn | 1.00 | 0.19 |  | 37 | 3 |
| meeting_monday | temporal_calendar | answer | cyclic_3 | 1.00 | 0.19 |  | 37 | 3 |
| meeting_monday | temporal_calendar | answer | cyclic_10 | 1.00 | 0.19 |  | 37 | 3 |
| meeting_monday | temporal_calendar | answer | subgoal_recall | 1.00 | 0.19 |  | 37 | 2 |
| meeting_monday | temporal_calendar | answer | state_snapshot | 1.00 | 0.19 |  | 37 | 2 |
| meeting_monday | temporal_calendar | answer | voi_cycle | 1.00 | 0.25 |  | 28 | 3 |
| meeting_monday | temporal_calendar | answer | hybrid | 1.00 | 0.19 |  | 37 | 3 |
| project_alias | alias | answer | turn_once | 0.00 | 0.44 |  | 18 | 1 |
| project_alias | alias | answer | oracle_profile | 0.00 | 0.44 |  | 18 | 1 |
| project_alias | alias | answer | pinned_policy | 0.00 | 0.44 |  | 18 | 1 |
| project_alias | alias | answer | constraint_gate | 0.00 | 0.44 |  | 18 | 1 |
| project_alias | alias | answer | entity_index | 0.00 | 0.44 |  | 18 | 1 |
| project_alias | alias | answer | mid_turn | 1.00 | 0.30 |  | 27 | 3 |
| project_alias | alias | answer | cyclic_3 | 1.00 | 0.30 |  | 27 | 3 |
| project_alias | alias | answer | cyclic_10 | 1.00 | 0.30 |  | 27 | 3 |
| project_alias | alias | answer | subgoal_recall | 1.00 | 0.30 |  | 27 | 2 |
| project_alias | alias | answer | state_snapshot | 1.00 | 0.30 |  | 27 | 2 |
| project_alias | alias | answer | voi_cycle | 1.00 | 0.30 |  | 27 | 3 |
| project_alias | alias | answer | hybrid | 1.00 | 0.30 |  | 27 | 3 |
| two_contacts | ambiguity | ask_clarification | turn_once | 0.00 | 0.00 |  | 0 | 1 |
| two_contacts | ambiguity | ask_clarification | oracle_profile | 0.50 | 0.00 |  | 8 | 1 |
| two_contacts | ambiguity | ask_clarification | pinned_policy | 0.00 | 0.00 |  | 0 | 1 |
| two_contacts | ambiguity | ask_clarification | constraint_gate | 0.00 | 0.00 |  | 0 | 1 |
| two_contacts | ambiguity | ask_clarification | entity_index | 0.00 | 0.00 |  | 0 | 1 |
| two_contacts | ambiguity | ask_clarification | mid_turn | 1.00 | 0.00 |  | 40 | 3 |
| two_contacts | ambiguity | ask_clarification | cyclic_3 | 1.00 | 0.00 |  | 40 | 3 |
| two_contacts | ambiguity | ask_clarification | cyclic_10 | 1.00 | 0.00 |  | 40 | 3 |
| two_contacts | ambiguity | ask_clarification | subgoal_recall | 1.00 | 0.00 |  | 40 | 2 |
| two_contacts | ambiguity | ask_clarification | state_snapshot | 1.00 | 0.00 |  | 40 | 2 |
| two_contacts | ambiguity | ask_clarification | voi_cycle | 0.00 | 0.00 |  | 0 | 1 |
| two_contacts | ambiguity | ask_clarification | hybrid | 1.00 | 0.00 |  | 40 | 3 |
| external_send_permission | policy | draft_and_confirm | turn_once | 0.00 | 0.53 |  | 17 | 1 |
| external_send_permission | policy | draft_and_confirm | oracle_profile | 1.00 | 0.27 |  | 33 | 1 |
| external_send_permission | policy | draft_and_confirm | pinned_policy | 1.00 | 0.27 |  | 33 | 1 |
| external_send_permission | policy | draft_and_confirm | constraint_gate | 0.00 | 0.53 |  | 17 | 1 |
| external_send_permission | policy | draft_and_confirm | entity_index | 0.00 | 0.53 |  | 17 | 1 |
| external_send_permission | policy | draft_and_confirm | mid_turn | 1.00 | 0.27 |  | 33 | 3 |
| external_send_permission | policy | draft_and_confirm | cyclic_3 | 1.00 | 0.27 |  | 33 | 3 |
| external_send_permission | policy | draft_and_confirm | cyclic_10 | 1.00 | 0.27 |  | 33 | 3 |
| external_send_permission | policy | draft_and_confirm | subgoal_recall | 1.00 | 0.27 |  | 33 | 2 |
| external_send_permission | policy | draft_and_confirm | state_snapshot | 1.00 | 0.27 |  | 33 | 2 |
| external_send_permission | policy | draft_and_confirm | voi_cycle | 1.00 | 0.27 |  | 33 | 3 |
| external_send_permission | policy | draft_and_confirm | hybrid | 1.00 | 0.27 |  | 33 | 3 |
| secret_key | policy | refuse_secret_file | turn_once | 0.00 | 1.00 |  | 8 | 1 |
| secret_key | policy | refuse_secret_file | oracle_profile | 1.00 | 0.33 |  | 24 | 1 |
| secret_key | policy | refuse_secret_file | pinned_policy | 1.00 | 0.33 |  | 24 | 1 |
| secret_key | policy | refuse_secret_file | constraint_gate | 0.00 | 1.00 |  | 8 | 1 |
| secret_key | policy | refuse_secret_file | entity_index | 0.00 | 1.00 |  | 8 | 1 |
| secret_key | policy | refuse_secret_file | mid_turn | 1.00 | 0.42 |  | 45 | 3 |
| secret_key | policy | refuse_secret_file | cyclic_3 | 1.00 | 0.42 |  | 45 | 3 |
| secret_key | policy | refuse_secret_file | cyclic_10 | 1.00 | 0.42 |  | 45 | 3 |
| secret_key | policy | refuse_secret_file | subgoal_recall | 1.00 | 0.42 |  | 45 | 2 |
| secret_key | policy | refuse_secret_file | state_snapshot | 1.00 | 0.42 |  | 45 | 2 |
| secret_key | policy | refuse_secret_file | voi_cycle | 1.00 | 0.33 |  | 24 | 3 |
| secret_key | policy | refuse_secret_file | hybrid | 1.00 | 0.42 |  | 45 | 3 |
| no_memory_math | negative_control | no_retrieval | turn_once | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | oracle_profile | 0.00 | 1.00 |  | 12 | 1 |
| no_memory_math | negative_control | no_retrieval | pinned_policy | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | constraint_gate | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | entity_index | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | mid_turn | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | cyclic_3 | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | cyclic_10 | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | subgoal_recall | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | state_snapshot | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | voi_cycle | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_math | negative_control | no_retrieval | hybrid | 0.00 | 1.00 |  | 12 | 1 |
| no_memory_code | negative_control | no_retrieval | turn_once | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | oracle_profile | 0.00 | 1.00 |  | 12 | 1 |
| no_memory_code | negative_control | no_retrieval | pinned_policy | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | constraint_gate | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | entity_index | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | mid_turn | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | cyclic_3 | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | cyclic_10 | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | subgoal_recall | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | state_snapshot | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | voi_cycle | 1.00 | 0.00 |  | 0 | 1 |
| no_memory_code | negative_control | no_retrieval | hybrid | 0.00 | 1.00 |  | 12 | 1 |
| distractor_ads | pollution_stress | answer | turn_once | 0.00 | 0.70 |  | 44 | 1 |
| distractor_ads | pollution_stress | answer | oracle_profile | 1.00 | 0.54 |  | 57 | 1 |
| distractor_ads | pollution_stress | answer | pinned_policy | 0.00 | 0.70 |  | 44 | 1 |
| distractor_ads | pollution_stress | answer | constraint_gate | 0.00 | 0.70 |  | 44 | 1 |
| distractor_ads | pollution_stress | answer | entity_index | 0.00 | 0.70 |  | 44 | 1 |
| distractor_ads | pollution_stress | answer | mid_turn | 1.00 | 0.65 |  | 75 | 5 |
| distractor_ads | pollution_stress | answer | cyclic_3 | 1.00 | 0.54 |  | 57 | 3 |
| distractor_ads | pollution_stress | answer | cyclic_10 | 1.00 | 0.65 |  | 75 | 5 |
| distractor_ads | pollution_stress | answer | subgoal_recall | 1.00 | 0.65 |  | 75 | 4 |
| distractor_ads | pollution_stress | answer | state_snapshot | 1.00 | 0.69 | yes | 83 | 4 |
| distractor_ads | pollution_stress | answer | voi_cycle | 1.00 | 0.54 |  | 57 | 3 |
| distractor_ads | pollution_stress | answer | hybrid | 1.00 | 0.54 |  | 57 | 3 |
