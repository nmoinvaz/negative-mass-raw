| check | mutation | expected | exit code | observed |
|---|---|---|---|---|
| `cld` | none | pass | 0 | pass |
| `cld` | lapse_coeff | fires | 1 | fires |
| `cld` | ham_coeff | fires | 1 | fires |
| `cld` | ghostsign_ham | silent | 0 | silent |
| `equiv` | none | pass | 0 | pass |
| `equiv` | ghostsign_ham | fires | 1 | fires |
| `equiv` | ghostdrop_slice | fires | 1 | fires |
| `equiv` | ghostsign_slice | fires | 1 | fires |
| `equiv` | ghost_speed | fires | 1 | fires |
| `equiv` | lapse_coeff | silent | 1 | fires MISMATCH |
| `equiv` | ham_coeff | silent | 1 | fires MISMATCH |
| `planted` | none | pass | 1 | fails declared NOT MET |
| `planted` | ghostsign_ham | fires | 1 | fires |
| `planted` | ghostdrop_slice | fires | 1 | fires |
| `constraint` | none | pass | 0 | pass |
| `constraint` | ghostsign_ham | fires | 1 | fires |
| `constraint` | ghostsign_slice | fires | 1 | fires |
| `constraint` | ghost_speed | silent | 0 | silent |
| `constraint` | lapse_coeff | silent | 0 | silent |
| `constraint` | ham_coeff | silent | 0 | silent |
| `diag` | none | pass | 0 | pass |
| `diag` | ghostsign_ham | fires | 1 | fires |
| `diag` | tpp_sign | fires | 1 | fires |
| `diag` | psi_input | fires | 1 | fires |
| `diag` | ghostsign_slice | silent | 0 | silent |
| `diag` | ghostdrop_slice | silent | 0 | silent |
| `fits` | none | pass | 0 | pass |
| `fits` | period | fires | 1 | fires |
| `fits` | window | fires | 1 | fires |
| `fits` | gamma_plant | fires | 1 | fires |
| `report` | none | pass | 0 | pass |
| `report` | plant_gamma | fires | 1 | fires |
| `report` | plant_Delta | fires | 1 | fires |
| `report` | plant_fade | fires | 1 | fires |
| `report` | plant_tpp | fires | 1 | fires |
| `report` | plant_control | fires | 1 | fires |
| `report` | one_dx | fires | 1 | fires |
| `report` | seam_key | fires | 1 | fires |
| `rates` | none | pass | 0 | pass |
