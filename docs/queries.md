# Model queries

Every query in every model of this repository, grouped by lifecycle phase.
The index is the one `verifyta` expects:

```powershell
verifyta --query-index 3 framework/models/core/Registration_Core.xml
```

The index is also the one recorded in `framework/query-catalog/`, so a named
query in the catalog maps to exactly one row of this page.
# All model queries

Queries are listed per model, with the index that `verifyta --query-index` expects.

## Bootstrap

| Model | # | Formula | Comment |
| --- | ---: | --- | --- |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 0 | `E<> attack_mode == NO_ATTACK and client_bootstrapped[0] and client_bootstrapped[1]` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 1 | `A[] not deadlock` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 2 | `// MITM PROPERTIES` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 3 | `E<> attack_mode == MITM_ATTACK and (message_tampered[0] or message_tampered[1])` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 4 | `A[] (attack_mode == MITM_ATTACK and message_tampered[0] imply !client_bootstrapped[0])` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 5 | `A[] (attack_mode == MITM_ATTACK and message_tampered[1] imply !client_bootstrapped[1])` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 6 | `A[] (message_tampered[0] imply attack_mode == MITM_ATTACK)` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 7 | `A[] (message_tampered[1] imply attack_mode == MITM_ATTACK)` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 8 | `E<> BootstrapHandler1.S_ALL_COMPLETE` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 9 | `// BS PROPERTIES` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 10 | `A[] (attack_mode == FAKE_BS_ATTACK and client_bs_type[0] == 2 imply !client_bootstrapped[0])` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 11 | `A[] (attack_mode == FAKE_BS_ATTACK and client_bs_type[1] == 2 imply !client_bootstrapped[1])` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 12 | `E<> (attack_mode == FAKE_BS_ATTACK and client_bs_type[0] == 2 and client_state[0] == CLIENT_STATE_ERROR)` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 13 | `E<> (attack_mode == FAKE_BS_ATTACK and client_bs_type[1] == 2 and client_state[1] == CLIENT_STATE_ERROR)` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 14 | `A[] (attack_mode == FAKE_BS_ATTACK and client_bootstrapped[0] imply client_bs_type[0] == 1)` |  |
| `LwM2M Models/Level 2/Bootstrap/Attacker_Bootstrap.xml` | 15 | `A[] (attack_mode == FAKE_BS_ATTACK and client_bootstrapped[1] imply client_bs_type[1] == 1)` |  |
| `LwM2M Models/Level 2/Bootstrap/DTLS_Bootstrap.xml` | 0 | `//DTLS ENABLED` |  |
| `LwM2M Models/Level 2/Bootstrap/DTLS_Bootstrap.xml` | 1 | `E<> (dtls_enabled and client_bootstrapped[0] and client_bootstrapped[1])` |  |
| `LwM2M Models/Level 2/Bootstrap/DTLS_Bootstrap.xml` | 2 | `A[] (dtls_enabled imply !(client_bs_type[0] == 2 or client_bs_type[1] == 2))` |  |
| `LwM2M Models/Level 2/Bootstrap/DTLS_Bootstrap.xml` | 3 | `A[] (dtls_enabled imply !(message_tampered[0] or message_tampered[1]))` |  |
| `LwM2M Models/Level 2/Bootstrap/DTLS_Bootstrap.xml` | 4 | `A[] not deadlock` |  |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 0 | `// NO DTLS NO RETRANSMISSION` |  |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 1 | `Pr[<=21000;200] (<> client_bootstrapped == 1)` | Parameters: α=0.05, ε=0.05, bucket width=1.2837, bucket count=14 Runs: 200 in total, 196 (98%) displayed, 4 (2%) remaining Span of displayed sample: [6.297, 24.27] Mean estimate of displayed sample: 15.09 ± 0.5877 (95% CI) |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 2 | `E[<=21000; 200] (max: notification_failed)` | Parameters: α=0.05, ε=0.05, bucket width=1, bucket count=3 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [0, 2] Mean estimate of displayed sample: 0.01 ± 0.0197 (95% CI) |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 3 | `// DTLS NO RETRANSMISSION` |  |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 4 | `Pr[<=21000;200] (<> client_bootstrapped == 1)` | Parameters: α=0.05, ε=0.05, bucket width=0.66429, bucket count=15 Runs: 200 in total, 198 (99%) displayed, 2 (1%) remaining Span of displayed sample: [102.02, 111.98] Mean estimate of displayed sample: 107.19 ± 0.39754 (95% CI) |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 5 | `E[<=21000; 200] (max: notification_failed)` | Parameters: α=0.05, ε=0.05, bucket width=1, bucket count=3 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [0, 2] Mean estimate of displayed sample: 0.01 ± 0.0197 (95% CI) |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 6 | `// DTLS CON` |  |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 7 | `Pr[<=21000;200] (<> client_bootstrapped == 1)` | Parameters: α=0.05, ε=0.05, bucket width=0.66494, bucket count=15 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [102.01, 111.98] Mean estimate of displayed sample: 106.91 ± 0.38156 (95% CI) |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 8 | `E[<=21000; 200] (max: notification_failed)` | Parameters: α=0.05, ε=0.05, bucket width=1, bucket count=2 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [0, 1] Mean estimate of displayed sample: 0.005 ± 0.00986 (95% CI) |
| `LwM2M Models/Level 3/Bootstrap/Smc_Seq_Bootstrap.xml` | 9 | `E[<=21000;200] (max: retransmission_count)` | Parameters: α=0.05, ε=0.05, bucket width=1, bucket count=4 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [0, 3] Mean estimate of displayed sample: 0.015 ± 0.0296 (95% CI) |
| `framework/models/core/Bootstrap_Core.xml` | 0 | `A[] not deadlock` | Deadlock freedom. |
| `framework/models/core/Bootstrap_Core.xml` | 1 | `E<> Client0.S_BOOTSTRAP_DONE and Client1.S_BOOTSTRAP_DONE` | Both clients can complete Bootstrap with valid configuration. |
| `framework/models/core/Bootstrap_Core.xml` | 2 | `A[] forall(c: client_id_t) (client_bootstrapped[c] imply config_verified[c])` | A bootstrapped client must have verified its configuration. |
| `framework/models/security/Bootstrap_Protected.xml` | 0 | `A[] not deadlock` | Deadlock freedom. |
| `framework/models/security/Bootstrap_Protected.xml` | 1 | `E<> Client0.S_BOOTSTRAP_DONE and Client1.S_BOOTSTRAP_DONE` | Both clients can complete Bootstrap with valid configuration. |
| `framework/models/security/Bootstrap_Protected.xml` | 2 | `A[] forall(c: client_id_t) (client_bootstrapped[c] imply config_verified[c])` | A bootstrapped client must have verified its configuration. |
| `framework/models/security/Bootstrap_Protected.xml` | 3 | `A[] forall(c: client_id_t) (fake_config_received[c] imply client_error[c])` | Fake bootstrap configuration is rejected. |
| `framework/models/security/Bootstrap_Protected.xml` | 4 | `A[] forall(c: client_id_t) (message_tampered[c] imply client_error[c])` | Tampered configuration is rejected. |
| `framework/models/security/Bootstrap_Protected.xml` | 5 | `A[] forall(c: client_id_t) (DTLS_ENABLED imply !(fake_config_received[c] or message_tampered[c]))` | DTLS profile blocks fake and tampered configuration paths. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 0 | `A[] not deadlock` | Deadlock freedom. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 1 | `E<> Client0.S_BOOTSTRAP_DONE and Client1.S_BOOTSTRAP_DONE` | Both clients can complete Bootstrap with valid configuration. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 2 | `A[] forall(c: client_id_t) (client_bootstrapped[c] imply config_verified[c])` | A bootstrapped client must have verified its configuration. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 3 | `A[] forall(c: client_id_t) (fake_config_received[c] and client_state[c] != CLIENT_STATE_BOOTSTRAPPING imply client_error[c])` | Fake bootstrap configuration is rejected after verification. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 4 | `A[] forall(c: client_id_t) (message_tampered[c] and client_state[c] != CLIENT_STATE_BOOTSTRAPPING imply client_error[c])` | Tampered configuration is rejected after verification. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 5 | `A[] forall(c: client_id_t) (DTLS_ENABLED imply !(fake_config_received[c] or message_tampered[c]))` | DTLS profile blocks fake and tampered configuration paths. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 6 | `E<> fake_config_received[0] and client_error[0]` | Without DTLS, fake Bootstrap configuration is reachable and rejected. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 7 | `E<> message_tampered[0] and client_error[0]` | Without DTLS, MITM-tampered configuration is reachable and rejected. |
| `framework/models/security/Bootstrap_NoDTLS_Attack.xml` | 8 | `A[] forall(c: client_id_t) (client_bootstrapped[c] imply received_config[c] == NORMAL_CONFIG)` | Even without DTLS, only valid configuration can lead to successful bootstrap. |
| `framework/models/smc/Bootstrap_SMC.xml` | 0 | `Pr[<=21000; 200] (<> client_bootstrapped[0])` | Probability that the shopfloor device completes Bootstrap before the onboarding deadline. |
| `framework/models/smc/Bootstrap_SMC.xml` | 1 | `Pr[<=21000; 200] (<> bootstrap_failed[0])` | Probability that Bootstrap fails after maximum retransmissions. |
| `framework/models/smc/Bootstrap_SMC.xml` | 2 | `E[<=21000; 200] (max: retransmission_count[0])` | Expected maximum retransmission count. |
| `framework/models/smc/Bootstrap_SMC.xml` | 3 | `E[<=21000; 200] (max: config_loss_count[0])` | Expected maximum lost configuration messages. |

## Registration

| Model | # | Formula | Comment |
| --- | ---: | --- | --- |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 0 | `A[] not deadlock` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 1 | `A[] forall(c: client_id_t) 
        (client_registered[c] imply 
         server_last_msg_id[c] >= client_message_id[c])` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 2 | `// NO ATTACK` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 3 | `A[] (attack_mode == NO_ATTACK imply !attack_detected)` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 4 | `E<> (attack_mode == NO_ATTACK and 
         forall(c: client_id_t) client_registered[c])` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 5 | `A[] (attack_mode == NO_ATTACK imply !attack_detected and !dos_throttling_active)` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 6 | `// REPLAY ATTACK` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 7 | `E<> (attack_mode == REPLAY_ATTACK and attack_detected)` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 8 | `E<> (attack_mode == REPLAY_ATTACK and 
         exists(c: client_id_t) client_registered[c])` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 9 | `A[] (attack_mode == REPLAY_ATTACK and replay_message_detected imply attack_detected)` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 10 | `//DOS ATTACK` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 11 | `E<> (attack_mode == DOS_ATTACK and dos_throttling_active)` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 12 | `E<> (attack_mode == DOS_ATTACK and 
         attack_counter >= MAX_ATTACKS and dos_throttling_active)` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 13 | `E<> (attack_mode == DOS_ATTACK and !dos_throttling_active and 
         exists(c: client_id_t) client_registered[c])` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 14 | `// GENERAL` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 15 | `E<> (client_given_chance[0])` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 16 | `E<> (client_given_chance[1])` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 17 | `E<> (client_state[0] == CLIENT_STATE_BOOTSTRAP_COMPLETE)` |  |
| `LwM2M Models/Level 2/Registration/Attacker_Registration.xml` | 18 | `E<> (client_state[1] == CLIENT_STATE_BOOTSTRAP_COMPLETE)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 0 | `A[] not deadlock` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 1 | `A[] forall(c: client_id_t) 
        (client_registered[c] imply 
         server_last_msg_id[c] >= client_message_id[c])` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 2 | `// REPLAY ATTACK` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 3 | `E<> (attack_mode == REPLAY_ATTACK and attack_detected)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 4 | `E<> (attack_mode == REPLAY_ATTACK and 
         exists(c: client_id_t) client_registered[c])` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 5 | `A[] (attack_mode == REPLAY_ATTACK and replay_message_detected imply attack_detected)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 6 | `//DOS ATTACK` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 7 | `E<> (attack_mode == DOS_ATTACK and dos_throttling_active)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 8 | `E<> (attack_mode == DOS_ATTACK and 
         attack_counter >= MAX_ATTACKS and dos_throttling_active)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 9 | `E<> (attack_mode == DOS_ATTACK and !dos_throttling_active and 
         exists(c: client_id_t) client_registered[c])` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 10 | `// GENERAL` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 11 | `E<> (client_given_chance[0])` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 12 | `E<> (client_given_chance[1])` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 13 | `E<> (client_state[0] == CLIENT_STATE_BOOTSTRAP_COMPLETE)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 14 | `E<> (client_state[1] == CLIENT_STATE_BOOTSTRAP_COMPLETE)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 15 | `// DTLS ENABLED` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 16 | `A[] (dtls_enabled imply !dos_throttling_active)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 17 | `E<> (dtls_enabled and forall(c: client_id_t) client_registered[c])` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 18 | `A[] (dtls_enabled imply !attack_detected)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 19 | `A[] (dtls_enabled imply replay_counter == 0)` |  |
| `LwM2M Models/Level 2/Registration/DTLS_Registration.xml` | 20 | `A[] not deadlock` |  |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 0 | `//NON + NON` |  |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 1 | `Pr[<=21000;200] (<> client_registered == 1)` | Parameters: α=0.05, ε=0.05, bucket width=2.2204e-16, bucket count=1 Runs: 200 in total, 199 (99.5%) displayed, 1 (0.5%) remaining Span of displayed sample: [1, 1] Mean estimate of displayed sample: ≈ 1 |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 2 | `E[<=21000;200] (max: notification_failed)` | Parameters: α=0.05, ε=0.05, bucket width=1, bucket count=2 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [0, 1] Mean estimate of displayed sample: 0.015 ± 0.017 (95% CI) |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 3 | `//DTLS + NON` |  |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 4 | `Pr[<=21000;200] (<> client_registered == 1)` | Parameters: α=0.05, ε=0.05, bucket width=2.2204e-16, bucket count=1 Runs: 200 in total, 198 (99%) displayed, 2 (1%) remaining Span of displayed sample: [98, 98] Mean estimate of displayed sample: ≈ 98 |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 5 | `E[<=21000;200] (max: notification_failed)` | Parameters: α=0.05, ε=0.05, bucket width=1, bucket count=2 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [0, 1] Mean estimate of displayed sample: 0.01 ± 0.0139 (95% CI) |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 6 | `//DTLS + CON` |  |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 7 | `Pr[<=21000;200] (<> client_registered == 1)` | Parameters: α=0.05, ε=0.05, bucket width=14.214, bucket count=15 Runs: 200 in total, 199 (99.5%) displayed, 1 (0.5%) remaining Span of displayed sample: [98, 311.21] Mean estimate of displayed sample: 99.071 ± 2.1128 (95% CI) |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 8 | `E[<=21000;200] (max: notification_failed)` | Parameters: α=0.05, ε=0.05, bucket width=1, bucket count=2 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [0, 1] Mean estimate of displayed sample: 0.005 ± 0.00986 (95% CI) |
| `LwM2M Models/Level 3/Registration/smc_seq_registration.xml` | 9 | `E[<=21000;200] (max: retransmission_count)` | Parameters: α=0.05, ε=0.05, bucket width=1, bucket count=2 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [0, 1] Mean estimate of displayed sample: 0.005 ± 0.00986 (95% CI) |
| `framework/models/security/Registration_Attack.xml` | 0 | `A[] not deadlock` | Deadlock freedom. |
| `framework/models/security/Registration_Attack.xml` | 1 | `E<> replay_message_detected and attack_detected` | Replay registration attack is reachable and detected. |
| `framework/models/security/Registration_Attack.xml` | 2 | `E<> dos_throttling_active` | DoS registration attack can trigger throttling. |
| `framework/models/security/Registration_Attack.xml` | 3 | `A[] (replay_message_detected imply attack_detected)` | A replayed registration is detected. |
| `framework/models/security/Registration_Attack.xml` | 4 | `A[] (dos_throttling_active imply attack_detected)` | DoS throttling implies attack detection. |
| `framework/models/security/Registration_BootstrapBinding.xml` | 0 | `A[] not deadlock` | Deadlock freedom for Bootstrap-to-Registration binding. |
| `framework/models/security/Registration_BootstrapBinding.xml` | 1 | `E<> Client0.S_REGISTERED and binding_verified[0]` | A correctly bound client can register. |
| `framework/models/security/Registration_BootstrapBinding.xml` | 2 | `E<> binding_violation[0] and registration_rejected[0]` | A rogue registration server or credential mismatch is reachable and rejected. |
| `framework/models/security/Registration_BootstrapBinding.xml` | 3 | `A[] client_registered[0] imply registration_server_id[0] == bootstrapped_server_id[0]` | A registered client must use the server identity provisioned during Bootstrap. |
| `framework/models/security/Registration_BootstrapBinding.xml` | 4 | `A[] client_registered[0] imply registration_credential[0] == bootstrapped_credential[0]` | A registered client must use the credential provisioned during Bootstrap. |
| `framework/models/security/Registration_BootstrapBinding.xml` | 5 | `A[] command_authorized[0] imply client_registered[0] and binding_verified[0]` | Industrial command authorization requires successful identity and credential binding. |
| `framework/models/security/Registration_BootstrapBinding.xml` | 6 | `A[] binding_violation[0] imply !rogue_registration_accepted[0]` | A binding violation cannot be accepted as a rogue registration. |
| `framework/models/core/Registration_Core.xml` | 0 | `A[] not deadlock` | Deadlock freedom. |
| `framework/models/core/Registration_Core.xml` | 1 | `E<> Client0.S_REGISTERED and Client1.S_REGISTERED` | Both clients can register after bootstrap. |
| `framework/models/core/Registration_Core.xml` | 2 | `A[] forall(c: client_id_t) (client_registered[c] imply bootstrap_completed[c])` | Registration is possible only after Bootstrap completion. |
| `framework/models/core/Registration_Core.xml` | 3 | `A[] forall(c: client_id_t) (client_registered[c] imply object_list_received[c])` | A registered client must have sent its object list. |
| `framework/models/core/Registration_Core.xml` | 4 | `A[] forall(c: client_id_t) (client_registered[c] imply server_last_msg_id[c] == client_message_id[c])` | Server records the fresh message id used for registration. |
| `framework/models/security/Registration_DeregisterOffline.xml` | 0 | `A[] not deadlock` | Deadlock freedom for Deregister and abnormal offline cleanup. |
| `framework/models/security/Registration_DeregisterOffline.xml` | 1 | `E<> deregister_ack_received[0]` | A registered client can explicitly deregister. |
| `framework/models/security/Registration_DeregisterOffline.xml` | 2 | `E<> offline_cleanup_done[0]` | The server can clean up an abnormally offline device. |
| `framework/models/security/Registration_DeregisterOffline.xml` | 3 | `A[] deregister_ack_received[0] imply !server_session_active[0]` | A deregistered device cannot retain an active server session. |
| `framework/models/security/Registration_DeregisterOffline.xml` | 4 | `A[] offline_cleanup_done[0] imply !server_session_active[0]` | An offline-cleaned device cannot retain an active server session. |
| `framework/models/security/Registration_DeregisterOffline.xml` | 5 | `A[] command_authorized[0] imply server_session_active[0] and !deregister_ack_received[0] and !offline_cleanup_done[0]` | Commands are authorized only before explicit or abnormal cleanup. |
| `framework/models/security/Registration_DeregisterOffline.xml` | 6 | `A[] deregister_ack_received[0] imply !command_authorized[0]` | Deregister cleanup disables command authorization. |
| `framework/models/security/Registration_DeregisterOffline.xml` | 7 | `A[] offline_cleanup_done[0] imply !command_authorized[0]` | Abnormal offline cleanup disables command authorization. |
| `framework/models/security/Registration_IdentityBinding.xml` | 0 | `A[] not deadlock` | Deadlock freedom for identity-bound registration. |
| `framework/models/security/Registration_IdentityBinding.xml` | 1 | `E<> Client0.S_REGISTERED and identity_binding_verified[0]` | The legitimate endpoint owner can register. |
| `framework/models/security/Registration_IdentityBinding.xml` | 2 | `E<> duplicate_endpoint_detected and Client1.S_REJECTED` | A cloned device using a duplicate endpoint is reachable and rejected. |
| `framework/models/security/Registration_IdentityBinding.xml` | 3 | `A[] duplicate_endpoint_detected imply attack_detected` | Duplicate endpoint detection raises an attack flag. |
| `framework/models/security/Registration_IdentityBinding.xml` | 4 | `A[] duplicate_endpoint_detected imply !client_registered[1]` | The cloned duplicate endpoint cannot become registered. |
| `framework/models/security/Registration_IdentityBinding.xml` | 5 | `A[] client_registered[0] imply server_session_owner[endpoint_id[0]] == OWNER_CLIENT0` | The legitimate device owns its endpoint session after registration. |
| `framework/models/security/Registration_IdentityBinding.xml` | 6 | `A[] server_session_owner[DUPLICATE_ENDPOINT_ID] == OWNER_CLIENT0 imply !command_authorized[1]` | The clone cannot receive command authorization after the legitimate owner is bound. |
| `framework/models/security/Registration_IdentityBinding.xml` | 7 | `A[] command_authorized[0] imply identity_binding_verified[0] and server_session_owner[endpoint_id[0]] == OWNER_CLIENT0` | Command authorization for the legitimate device requires successful identity binding and preserved endpoint ownership. |
| `framework/models/security/Registration_Lifecycle.xml` | 0 | `A[] not deadlock` | Deadlock freedom for registration lifecycle. |
| `framework/models/security/Registration_Lifecycle.xml` | 1 | `E<> update_ack_received[0]` | A registered client can renew its registration lifetime via Update. |
| `framework/models/security/Registration_Lifecycle.xml` | 2 | `E<> lifetime_expired[0]` | The server can expire a stale registration if no timely Update is performed. |
| `framework/models/security/Registration_Lifecycle.xml` | 3 | `A[] lifetime_expired[0] imply !server_session_active[0]` | An expired registration cannot remain an active server session. |
| `framework/models/security/Registration_Lifecycle.xml` | 4 | `A[] command_authorized[0] imply server_session_active[0] and !lifetime_expired[0]` | Industrial commands are authorized only for active non-expired registrations. |
| `framework/models/security/Registration_Lifecycle.xml` | 5 | `A[] (lifetime_renewed[0] and !lifetime_expired[0]) imply client_registered[0]` | A renewed non-expired lifetime belongs to a registered client. |
| `framework/models/security/Registration_Lifecycle.xml` | 6 | `E<> update_count[0] == MAX_UPDATES and server_session_active[0]` | The bounded lifecycle can cover multiple successful Update cycles. |
| `framework/models/smc/Registration_SMC.xml` | 0 | `Pr[<=21000; 200] (<> client_registered[0])` | Probability that a bootstrapped shopfloor device registers before the deadline. |
| `framework/models/smc/Registration_SMC.xml` | 1 | `Pr[<=21000; 200] (<> registration_failed[0])` | Probability that registration fails after maximum retransmissions. |
| `framework/models/smc/Registration_SMC.xml` | 2 | `E[<=21000; 200] (max: retransmission_count[0])` | Expected maximum retransmission count. |
| `framework/models/smc/Registration_SMC.xml` | 3 | `E[<=21000; 200] (max: register_loss_count[0] + object_loss_count[0])` | Expected maximum lost registration messages. |

## Observation

| Model | # | Formula | Comment |
| --- | ---: | --- | --- |
| `framework/models/core/Observation_Core.xml` | 0 | `A[] not deadlock` | Deadlock freedom. |
| `framework/models/core/Observation_Core.xml` | 1 | `E<> ObservationHandler1.S_COMPLETED` | The bounded Observation workflow can complete. |
| `framework/models/core/Observation_Core.xml` | 2 | `E<> notification_received[0] == MAX_NOTIFICATIONS_PER_OBSERVATION` | A client can receive the bounded number of notifications before cancellation. |
| `framework/models/core/Observation_Core.xml` | 3 | `E<> client_observed[0]` | An Observation relation can be established for a client. |
| `framework/models/core/Observation_Core.xml` | 4 | `A[] forall(c: client_id_t) notification_received[c] <= MAX_NOTIFICATIONS_PER_OBSERVATION` | The bounded monitoring cycle caps notification count per client. |
| `LwM2M Models/Level 2/Observation/Attacker_Observation.xml` | 0 | `A[] not deadlock` |  |
| `LwM2M Models/Level 2/Observation/Attacker_Observation.xml` | 1 | `E<> attack_mode == NO_ATTACK and ObservationHandler1.S_COMPLETED` |  |
| `LwM2M Models/Level 2/Observation/Attacker_Observation.xml` | 2 | `// TAMPER` |  |
| `LwM2M Models/Level 2/Observation/Attacker_Observation.xml` | 3 | `E<> attack_mode == TAMPER_NOTIFY and (notification_tampered[0] or notification_tampered[1])` |  |
| `LwM2M Models/Level 2/Observation/Attacker_Observation.xml` | 4 | `E<> attack_mode == TAMPER_NOTIFY and ObservationHandler1.S_COMPLETED` |  |
| `LwM2M Models/Level 2/Observation/Attacker_Observation.xml` | 5 | `// REPLAY` |  |
| `LwM2M Models/Level 2/Observation/Attacker_Observation.xml` | 6 | `E<> (attack_mode == REPLAY_NOTIFY and replay_count > 0)` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 0 | `A[] not deadlock` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 1 | `E<> attack_mode == NO_ATTACK and ObservationHandler1.S_COMPLETED` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 2 | `// TAMPER` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 3 | `E<> attack_mode == TAMPER_NOTIFY and (notification_tampered[0] or notification_tampered[1])` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 4 | `E<> attack_mode == TAMPER_NOTIFY and ObservationHandler1.S_COMPLETED` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 5 | `// REPLAY` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 6 | `E<> (attack_mode == REPLAY_NOTIFY and replay_count > 0)` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 7 | `//OSCORE ENABLED` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 8 | `A[] (oscore_enabled imply !(notification_tampered[0] or notification_tampered[1]))` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 9 | `A[] (oscore_enabled imply replay_count == 0)` |  |
| `LwM2M Models/Level 2/Observation/Oscore_Observation.xml` | 10 | `E<> (oscore_enabled and attack_mode == NO_ATTACK and ObservationHandler1.S_COMPLETED)` |  |
| `framework/models/smc/Smc_Observation_Non_Non.xml` | 0 | `// NO SECURITY NO RERTRANSMISSION` |  |
| `framework/models/smc/Smc_Observation_Non_Non.xml` | 1 | `Pr[<=210000; 200] (<> ObservationHandler1.S_COMPLETED)` |  |
| `framework/models/smc/Smc_Observation_Non_Non.xml` | 2 | `Pr[<=210000; 200] (<> notification_sent[0] > 0)` | Parameters: α=0.05, ε=0.05, bucket width=38.368, bucket count=15 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [1.493, 577] Mean estimate of displayed sample: 109.2 ± 13.47 (95% CI) |
| `framework/models/smc/Smc_Observation_Non_Non.xml` | 3 | `Pr[<=210000; 200] (<> notification_received[0] > 0)` | Parameters: α=0.05, ε=0.05, bucket width=28.476, bucket count=15 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [1.261, 428.4] Mean estimate of displayed sample: 92.55 ± 11.89 (95% CI) |
| `framework/models/smc/Smc_Observation_Non_Non.xml` | 4 | `E[<=210000; 200] (max: notification_received[0])` | Parameters: α=0.05, ε=0.05, bucket width=7, bucket count=16 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [977, 1087] Mean estimate of displayed sample: 1033.54 ± 2.73956 (95% CI) |
| `framework/models/smc/Smc_Observation_OSCORE_Non.xml` | 0 | `// OSCORE NO RETRANSMISSION` |  |
| `framework/models/smc/Smc_Observation_OSCORE_Non.xml` | 1 | `E[<=210000; 200] (max: notification_received[0])` | Parameters: α=0.05, ε=0.05, bucket width=7, bucket count=16 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [910, 1019] Mean estimate of displayed sample: 961.87 ± 2.88375 (95% CI) |
| `framework/models/smc/Smc_Observation_OSCORE_Non.xml` | 2 | `Pr[<=210000; 200] (<> notification_received[0] > 0)` | Parameters: α=0.05, ε=0.05, bucket width=35.809, bucket count=15 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [9.663, 546.8] Mean estimate of displayed sample: 112.3 ± 13.64 (95% CI) |
| `framework/models/smc/Smc_Observation_OSCORE_Retransmission.xml` | 0 | `//OSCORE RETRANSMISSION` |  |
| `framework/models/smc/Smc_Observation_OSCORE_Retransmission.xml` | 1 | `Pr[<=210000; 500] (<> notification_received[0] > 0)` | Parameters: α=0.05, ε=0.05, bucket width=23.197, bucket count=23 Runs: 500 in total, 500 (100%) displayed, 0 (0%) remaining Span of displayed sample: [9.239, 542.8] Mean estimate of displayed sample: 109 ± 8.362 (95% CI) |
| `framework/models/smc/Smc_Observation_OSCORE_Retransmission.xml` | 2 | `E[<=210000; 200] (max: notification_received[0])` | Parameters: α=0.05, ε=0.05, bucket width=7, bucket count=16 Runs: 200 in total, 200 (100%) displayed, 0 (0%) remaining Span of displayed sample: [934, 1042] Mean estimate of displayed sample: 986.66 ± 2.95501 (95% CI) |
| `framework/models/security/Observation_LongLived_Reset.xml` | 0 | `A[] not deadlock` | Deadlock freedom. |
| `framework/models/security/Observation_LongLived_Reset.xml` | 1 | `E<> ObservationHandler1.S_COMPLETED` | The observation workflow can complete for all clients. |
| `framework/models/security/Observation_LongLived_Reset.xml` | 2 | `E<> notification_received[0] == MAX_NOTIFICATIONS_PER_OBSERVATION and !reset_received[0]` | A long-lived observation can receive multiple notifications before cancellation. |
| `framework/models/security/Observation_LongLived_Reset.xml` | 3 | `E<> reset_received[0]` | A CoAP Reset path is reachable. |
| `framework/models/security/Observation_LongLived_Reset.xml` | 4 | `A[] forall(c: client_id_t) (reset_received[c] imply !client_observed[c])` | After Reset, the client is no longer observed. |
| `framework/models/security/Observation_LongLived_Reset.xml` | 5 | `A[] forall(c: client_id_t) notification_received[c] <= MAX_NOTIFICATIONS_PER_OBSERVATION` | The bounded monitoring cycle caps notification count per client. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 0 | `A[] not deadlock` | Deadlock freedom. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 1 | `E<> ObservationHandler1.S_COMPLETED` | The observation workflow can complete for all clients. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 2 | `E<> notification_received[0] == MAX_NOTIFICATIONS_PER_OBSERVATION and !reset_received[0]` | A long-lived observation can receive multiple notifications before cancellation. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 3 | `E<> reset_received[0]` | A CoAP Reset path is reachable. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 4 | `A[] forall(c: client_id_t) (reset_received[c] imply !client_observed[c])` | After Reset, the client is no longer observed. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 5 | `A[] forall(c: client_id_t) notification_received[c] <= MAX_NOTIFICATIONS_PER_OBSERVATION` | The bounded monitoring cycle caps notification count per client. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 6 | `Pr[<=210000; 200] (<> notification_received[0] > 0)` | Probability that client 0 delivers at least one notification. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 7 | `Pr[<=210000; 200] (<> notification_received[0] == MAX_NOTIFICATIONS_PER_OBSERVATION)` | Probability that client 0 completes the bounded long-lived observation cycle. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 8 | `Pr[<=210000; 200] (<> reset_received[0])` | Probability that client 0 receives a CoAP Reset. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 9 | `E[<=210000; 200] (max: notification_received[0])` | Expected maximum notifications received from client 0. |
| `framework/models/smc/Observation_LongLived_Reset_SMC.xml` | 10 | `E[<=210000; 200] (max: notification_lost[0])` | Expected maximum lost notifications from client 0. |
| `framework/models/security/Observation_OSCORE_Security.xml` | 0 | `A[] not deadlock` |  |
| `framework/models/security/Observation_OSCORE_Security.xml` | 1 | `E<> (oscore_enabled and attack_mode == NO_ATTACK and ObservationHandler1.S_COMPLETED)` |  |
| `framework/models/security/Observation_OSCORE_Security.xml` | 2 | `A[] (oscore_enabled imply !(notification_tampered[0] or notification_tampered[1]))` |  |
| `framework/models/security/Observation_OSCORE_Security.xml` | 3 | `A[] (oscore_enabled imply replay_count == 0)` |  |

## Industrial

| Model | # | Formula | Comment |
| --- | ---: | --- | --- |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 0 | `A[] not deadlock` | Deadlock freedom for the industrial policy monitor scenario. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 1 | `E<> Client0.S_REGISTERED and command_authorized[0]` | The legitimate device can be admitted and command-authorized. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 2 | `E<> duplicate_endpoint_detected and cloned_device_rejected[1]` | The cloned duplicate endpoint is detected and rejected by policy. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 3 | `E<> deregister_ack_received[0] and stale_session_cleaned[0]` | Explicit Deregister leads to stale-session cleanup. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 4 | `E<> offline_cleanup_done[0] and stale_session_cleaned[0]` | Abnormal offline cleanup leads to stale-session cleanup. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 5 | `A[] command_authorized[0] imply server_session_active[0] and binding_verified[0] and identity_binding_verified[0]` | Command authorization requires an active, binding-verified, identity-verified session. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 6 | `A[] cloned_device_rejected[1] imply !client_registered[1] and !command_authorized[1] and cloned_device_alarm` | A rejected cloned endpoint cannot be registered or command-authorized. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 7 | `A[] stale_session_cleaned[0] imply !server_session_active[0] and !command_authorized[0]` | Stale-session cleanup removes both the server session and command authorization. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 8 | `A[] duplicate_endpoint_detected imply attack_detected` | Duplicate endpoint detection is treated as an industrial attack signal. |
| `framework/models/security/IndustrialPolicy_BindingCleanup.xml` | 9 | `A[] !command_authorized[1]` | The cloned client is never command-authorized. |

## Other

| Model | # | Formula | Comment |
| --- | ---: | --- | --- |
| `LwM2M Models/Level 1/BaselineModel.xml` | 0 | `E<> (Client1.S_BOOTSTRAP_DONE)` |  |
| `LwM2M Models/Level 1/BaselineModel.xml` | 1 | `E<> (Client2.S_BOOTSTRAP_DONE)` |  |
| `LwM2M Models/Level 1/BaselineModel.xml` | 2 | `E<> (Client1.S_REGISTERED and Client2.S_REGISTERED)` |  |
| `LwM2M Models/Level 1/BaselineModel.xml` | 3 | `E<> (ObservationHandler1.S_COMPLETED)` |  |
| `LwM2M Models/Level 1/BaselineModel.xml` | 4 | `A[] not deadlock` |  |
| `LwM2M Models/Level 1/BaselineModel.xml` | 5 | `A[] (notification_count <= MAX_OBSERVATION_CYCLES)` |  |

Total: 210 queries in 26 models.