# Execution Topology Graphs

This document contains the Mermaid dependency and topology diagrams for **topo-lab** (extracted from [Experiment.md](Experiment.md) for faster rendering).

## Generated decompositions

### django__django-11099 - Opus harness (3 nodes)

```mermaid
flowchart TD
    fix_validators[fix_validators]
    add_tests[add_tests]
    make_diff[make_diff]
    fix_validators --> make_diff
    add_tests --> make_diff
    style make_diff stroke-width:3px
```

### django__django-11099 - Haiku harness (8 nodes)

```mermaid
flowchart TD
    read_validators[read_validators]
    read_validator_tests[read_validator_tests]
    identify_issue[identify_issue]
    check_test_coverage[check_test_coverage]
    update_validators[update_validators]
    verify_regex_change[verify_regex_change]
    create_test_case[create_test_case]
    generate_diff[generate_diff]
    read_validators --> identify_issue
    read_validator_tests --> check_test_coverage
    identify_issue --> update_validators
    update_validators --> verify_regex_change
    check_test_coverage --> create_test_case
    verify_regex_change --> create_test_case
    create_test_case --> generate_diff
    style generate_diff stroke-width:3px
```

### sympy__sympy-18087 - Opus harness (6 nodes)

```mermaid
flowchart TD
    investigate_root_cause[investigate_root_cause]
    inspect_trigsimp_paths[inspect_trigsimp_paths]
    design_fix[design_fix]
    apply_fix[apply_fix]
    add_tests[add_tests]
    assemble_diff[assemble_diff]
    investigate_root_cause --> design_fix
    inspect_trigsimp_paths --> design_fix
    design_fix --> apply_fix
    design_fix --> add_tests
    apply_fix --> assemble_diff
    add_tests --> assemble_diff
    style assemble_diff stroke-width:3px
```

### sympy__sympy-18087 - Haiku harness (10 nodes)

```mermaid
flowchart TD
    create_test[create_test]
    examine_trigsimp[examine_trigsimp]
    examine_fu[examine_fu]
    examine_radsimp[examine_radsimp]
    identify_root_cause[identify_root_cause]
    fix_simplification[fix_simplification]
    verify_fix[verify_fix]
    run_existing_tests[run_existing_tests]
    add_regression_test[add_regression_test]
    generate_diff[generate_diff]
    examine_trigsimp --> identify_root_cause
    examine_fu --> identify_root_cause
    examine_radsimp --> identify_root_cause
    identify_root_cause --> fix_simplification
    create_test --> verify_fix
    fix_simplification --> verify_fix
    fix_simplification --> run_existing_tests
    verify_fix --> add_regression_test
    add_regression_test --> generate_diff
    run_existing_tests --> generate_diff
    style generate_diff stroke-width:3px
```

## Rendered topologies

<!-- TOPOLOGIES:BEGIN -->

### django__django-11099 - haiku harness

**sequential** - 8 waves, max width 1

```mermaid
flowchart TD
    read_validators[read_validators]
    read_validator_tests[read_validator_tests]
    identify_issue[identify_issue]
    check_test_coverage[check_test_coverage]
    update_validators[update_validators]
    verify_regex_change[verify_regex_change]
    create_test_case[create_test_case]
    generate_diff[generate_diff]
    read_validator_tests --> check_test_coverage
    check_test_coverage --> read_validators
    read_validators --> identify_issue
    identify_issue --> update_validators
    update_validators --> verify_regex_change
    verify_regex_change --> create_test_case
    create_test_case --> generate_diff
    style generate_diff stroke-width:3px
```

**parallel** - 6 waves, max width 2

```mermaid
flowchart TD
    read_validators[read_validators]
    read_validator_tests[read_validator_tests]
    identify_issue[identify_issue]
    check_test_coverage[check_test_coverage]
    update_validators[update_validators]
    verify_regex_change[verify_regex_change]
    create_test_case[create_test_case]
    generate_diff[generate_diff]
    read_validators --> identify_issue
    read_validator_tests --> check_test_coverage
    identify_issue --> update_validators
    update_validators --> verify_regex_change
    check_test_coverage --> create_test_case
    verify_regex_change --> create_test_case
    create_test_case --> generate_diff
    style generate_diff stroke-width:3px
```

**overparallel** - 2 waves, max width 7

```mermaid
flowchart TD
    read_validators[read_validators]
    read_validator_tests[read_validator_tests]
    identify_issue[identify_issue]
    check_test_coverage[check_test_coverage]
    update_validators[update_validators]
    verify_regex_change[verify_regex_change]
    create_test_case[create_test_case]
    generate_diff[generate_diff]
    read_validators --> generate_diff
    read_validator_tests --> generate_diff
    identify_issue --> generate_diff
    read_validators -.-> identify_issue
    check_test_coverage --> generate_diff
    read_validator_tests -.-> check_test_coverage
    update_validators --> generate_diff
    identify_issue -.-> update_validators
    verify_regex_change --> generate_diff
    update_validators -.-> verify_regex_change
    create_test_case --> generate_diff
    check_test_coverage -.-> create_test_case
    verify_regex_change -.-> create_test_case
    style generate_diff stroke-width:3px
```

### django__django-11099 - opus harness

**sequential** - 3 waves, max width 1

```mermaid
flowchart TD
    fix_validators[fix_validators]
    add_tests[add_tests]
    make_diff[make_diff]
    add_tests --> fix_validators
    fix_validators --> make_diff
    style make_diff stroke-width:3px
```

**parallel** - 2 waves, max width 2

```mermaid
flowchart TD
    fix_validators[fix_validators]
    add_tests[add_tests]
    make_diff[make_diff]
    fix_validators --> make_diff
    add_tests --> make_diff
    style make_diff stroke-width:3px
```

**overparallel** - 2 waves, max width 2

```mermaid
flowchart TD
    fix_validators[fix_validators]
    add_tests[add_tests]
    make_diff[make_diff]
    fix_validators --> make_diff
    add_tests --> make_diff
    style make_diff stroke-width:3px
```

### sympy__sympy-18087 - haiku harness

**sequential** - 10 waves, max width 1

```mermaid
flowchart TD
    create_test[create_test]
    examine_trigsimp[examine_trigsimp]
    examine_fu[examine_fu]
    examine_radsimp[examine_radsimp]
    identify_root_cause[identify_root_cause]
    fix_simplification[fix_simplification]
    verify_fix[verify_fix]
    run_existing_tests[run_existing_tests]
    add_regression_test[add_regression_test]
    generate_diff[generate_diff]
    create_test --> examine_fu
    examine_fu --> examine_radsimp
    examine_radsimp --> examine_trigsimp
    examine_trigsimp --> identify_root_cause
    identify_root_cause --> fix_simplification
    fix_simplification --> run_existing_tests
    run_existing_tests --> verify_fix
    verify_fix --> add_regression_test
    add_regression_test --> generate_diff
    style generate_diff stroke-width:3px
```

**parallel** - 6 waves, max width 4

```mermaid
flowchart TD
    create_test[create_test]
    examine_trigsimp[examine_trigsimp]
    examine_fu[examine_fu]
    examine_radsimp[examine_radsimp]
    identify_root_cause[identify_root_cause]
    fix_simplification[fix_simplification]
    verify_fix[verify_fix]
    run_existing_tests[run_existing_tests]
    add_regression_test[add_regression_test]
    generate_diff[generate_diff]
    examine_trigsimp --> identify_root_cause
    examine_fu --> identify_root_cause
    examine_radsimp --> identify_root_cause
    identify_root_cause --> fix_simplification
    create_test --> verify_fix
    fix_simplification --> verify_fix
    fix_simplification --> run_existing_tests
    verify_fix --> add_regression_test
    add_regression_test --> generate_diff
    run_existing_tests --> generate_diff
    style generate_diff stroke-width:3px
```

**overparallel** - 2 waves, max width 9

```mermaid
flowchart TD
    create_test[create_test]
    examine_trigsimp[examine_trigsimp]
    examine_fu[examine_fu]
    examine_radsimp[examine_radsimp]
    identify_root_cause[identify_root_cause]
    fix_simplification[fix_simplification]
    verify_fix[verify_fix]
    run_existing_tests[run_existing_tests]
    add_regression_test[add_regression_test]
    generate_diff[generate_diff]
    create_test --> generate_diff
    examine_trigsimp --> generate_diff
    examine_fu --> generate_diff
    examine_radsimp --> generate_diff
    identify_root_cause --> generate_diff
    examine_trigsimp -.-> identify_root_cause
    examine_fu -.-> identify_root_cause
    examine_radsimp -.-> identify_root_cause
    fix_simplification --> generate_diff
    identify_root_cause -.-> fix_simplification
    verify_fix --> generate_diff
    create_test -.-> verify_fix
    fix_simplification -.-> verify_fix
    run_existing_tests --> generate_diff
    fix_simplification -.-> run_existing_tests
    add_regression_test --> generate_diff
    verify_fix -.-> add_regression_test
    style generate_diff stroke-width:3px
```

### sympy__sympy-18087 - opus harness

**sequential** - 6 waves, max width 1

```mermaid
flowchart TD
    investigate_root_cause[investigate_root_cause]
    inspect_trigsimp_paths[inspect_trigsimp_paths]
    design_fix[design_fix]
    apply_fix[apply_fix]
    add_tests[add_tests]
    assemble_diff[assemble_diff]
    inspect_trigsimp_paths --> investigate_root_cause
    investigate_root_cause --> design_fix
    design_fix --> add_tests
    add_tests --> apply_fix
    apply_fix --> assemble_diff
    style assemble_diff stroke-width:3px
```

**parallel** - 4 waves, max width 2

```mermaid
flowchart TD
    investigate_root_cause[investigate_root_cause]
    inspect_trigsimp_paths[inspect_trigsimp_paths]
    design_fix[design_fix]
    apply_fix[apply_fix]
    add_tests[add_tests]
    assemble_diff[assemble_diff]
    investigate_root_cause --> design_fix
    inspect_trigsimp_paths --> design_fix
    design_fix --> apply_fix
    design_fix --> add_tests
    apply_fix --> assemble_diff
    add_tests --> assemble_diff
    style assemble_diff stroke-width:3px
```

**overparallel** - 2 waves, max width 5

```mermaid
flowchart TD
    investigate_root_cause[investigate_root_cause]
    inspect_trigsimp_paths[inspect_trigsimp_paths]
    design_fix[design_fix]
    apply_fix[apply_fix]
    add_tests[add_tests]
    assemble_diff[assemble_diff]
    investigate_root_cause --> assemble_diff
    inspect_trigsimp_paths --> assemble_diff
    design_fix --> assemble_diff
    investigate_root_cause -.-> design_fix
    inspect_trigsimp_paths -.-> design_fix
    apply_fix --> assemble_diff
    design_fix -.-> apply_fix
    add_tests --> assemble_diff
    design_fix -.-> add_tests
    style assemble_diff stroke-width:3px
```

<!-- TOPOLOGIES:END -->

## Rendered gradient topologies

<!-- TOPOLOGIES2:BEGIN -->

### django__django-11019 - haiku harness

**sequential** - 7 waves, max width 1

```mermaid
flowchart TD
    examine_media_code[examine_media_code]
    examine_test_media[examine_test_media]
    analyze_problem[analyze_problem]
    create_test_case[create_test_case]
    fix_media_merge[fix_media_merge]
    verify_fix[verify_fix]
    generate_diff[generate_diff]
    examine_media_code --> analyze_problem
    analyze_problem --> examine_test_media
    examine_test_media --> create_test_case
    create_test_case --> fix_media_merge
    fix_media_merge --> verify_fix
    verify_fix --> generate_diff
    style generate_diff stroke-width:3px
```

**parallel** - 5 waves, max width 2

```mermaid
flowchart TD
    examine_media_code[examine_media_code]
    examine_test_media[examine_test_media]
    analyze_problem[analyze_problem]
    create_test_case[create_test_case]
    fix_media_merge[fix_media_merge]
    verify_fix[verify_fix]
    generate_diff[generate_diff]
    examine_media_code --> analyze_problem
    examine_test_media --> create_test_case
    analyze_problem --> fix_media_merge
    create_test_case --> verify_fix
    fix_media_merge --> verify_fix
    fix_media_merge --> generate_diff
    verify_fix --> generate_diff
    style generate_diff stroke-width:3px
```

**cut25** - 4 waves, max width 4

```mermaid
flowchart TD
    examine_media_code[examine_media_code]
    examine_test_media[examine_test_media]
    analyze_problem[analyze_problem]
    create_test_case[create_test_case]
    fix_media_merge[fix_media_merge]
    verify_fix[verify_fix]
    generate_diff[generate_diff]
    examine_media_code -.-> analyze_problem
    examine_test_media -.-> create_test_case
    analyze_problem --> fix_media_merge
    create_test_case --> verify_fix
    fix_media_merge --> verify_fix
    fix_media_merge --> generate_diff
    verify_fix --> generate_diff
    examine_media_code --> generate_diff
    examine_test_media --> generate_diff
    style generate_diff stroke-width:3px
```

**cut50** - 3 waves, max width 5

```mermaid
flowchart TD
    examine_media_code[examine_media_code]
    examine_test_media[examine_test_media]
    analyze_problem[analyze_problem]
    create_test_case[create_test_case]
    fix_media_merge[fix_media_merge]
    verify_fix[verify_fix]
    generate_diff[generate_diff]
    examine_media_code -.-> analyze_problem
    examine_test_media -.-> create_test_case
    analyze_problem -.-> fix_media_merge
    create_test_case --> verify_fix
    fix_media_merge --> verify_fix
    fix_media_merge --> generate_diff
    verify_fix --> generate_diff
    examine_media_code --> generate_diff
    examine_test_media --> generate_diff
    analyze_problem --> generate_diff
    style generate_diff stroke-width:3px
```

**cut75** - 3 waves, max width 5

```mermaid
flowchart TD
    examine_media_code[examine_media_code]
    examine_test_media[examine_test_media]
    analyze_problem[analyze_problem]
    create_test_case[create_test_case]
    fix_media_merge[fix_media_merge]
    verify_fix[verify_fix]
    generate_diff[generate_diff]
    examine_media_code -.-> analyze_problem
    examine_test_media -.-> create_test_case
    analyze_problem -.-> fix_media_merge
    create_test_case -.-> verify_fix
    fix_media_merge --> verify_fix
    fix_media_merge --> generate_diff
    verify_fix --> generate_diff
    examine_media_code --> generate_diff
    examine_test_media --> generate_diff
    analyze_problem --> generate_diff
    create_test_case --> generate_diff
    style generate_diff stroke-width:3px
```

**overparallel** - 2 waves, max width 6

```mermaid
flowchart TD
    examine_media_code[examine_media_code]
    examine_test_media[examine_test_media]
    analyze_problem[analyze_problem]
    create_test_case[create_test_case]
    fix_media_merge[fix_media_merge]
    verify_fix[verify_fix]
    generate_diff[generate_diff]
    examine_media_code --> generate_diff
    examine_test_media --> generate_diff
    analyze_problem --> generate_diff
    examine_media_code -.-> analyze_problem
    create_test_case --> generate_diff
    examine_test_media -.-> create_test_case
    fix_media_merge --> generate_diff
    analyze_problem -.-> fix_media_merge
    verify_fix --> generate_diff
    create_test_case -.-> verify_fix
    fix_media_merge -.-> verify_fix
    style generate_diff stroke-width:3px
```

### django__django-11019 - opus harness

**sequential** - 5 waves, max width 1

```mermaid
flowchart TD
    analyze_media[analyze_media]
    study_tests[study_tests]
    implement_merge[implement_merge]
    update_tests[update_tests]
    assemble_diff[assemble_diff]
    analyze_media --> study_tests
    study_tests --> implement_merge
    implement_merge --> update_tests
    update_tests --> assemble_diff
    style assemble_diff stroke-width:3px
```

**parallel** - 4 waves, max width 2

```mermaid
flowchart TD
    analyze_media[analyze_media]
    study_tests[study_tests]
    implement_merge[implement_merge]
    update_tests[update_tests]
    assemble_diff[assemble_diff]
    analyze_media --> implement_merge
    study_tests --> implement_merge
    implement_merge --> update_tests
    study_tests --> update_tests
    implement_merge --> assemble_diff
    update_tests --> assemble_diff
    style assemble_diff stroke-width:3px
```

**cut25** - 4 waves, max width 2

```mermaid
flowchart TD
    analyze_media[analyze_media]
    study_tests[study_tests]
    implement_merge[implement_merge]
    update_tests[update_tests]
    assemble_diff[assemble_diff]
    analyze_media -.-> implement_merge
    study_tests --> implement_merge
    implement_merge --> update_tests
    study_tests --> update_tests
    implement_merge --> assemble_diff
    update_tests --> assemble_diff
    analyze_media --> assemble_diff
    style assemble_diff stroke-width:3px
```

**cut50** - 3 waves, max width 3

```mermaid
flowchart TD
    analyze_media[analyze_media]
    study_tests[study_tests]
    implement_merge[implement_merge]
    update_tests[update_tests]
    assemble_diff[assemble_diff]
    analyze_media -.-> implement_merge
    study_tests -.-> implement_merge
    implement_merge --> update_tests
    study_tests --> update_tests
    implement_merge --> assemble_diff
    update_tests --> assemble_diff
    analyze_media --> assemble_diff
    style assemble_diff stroke-width:3px
```

**cut75** - 3 waves, max width 3

```mermaid
flowchart TD
    analyze_media[analyze_media]
    study_tests[study_tests]
    implement_merge[implement_merge]
    update_tests[update_tests]
    assemble_diff[assemble_diff]
    analyze_media -.-> implement_merge
    study_tests -.-> implement_merge
    implement_merge -.-> update_tests
    study_tests --> update_tests
    implement_merge --> assemble_diff
    update_tests --> assemble_diff
    analyze_media --> assemble_diff
    style assemble_diff stroke-width:3px
```

**overparallel** - 2 waves, max width 4

```mermaid
flowchart TD
    analyze_media[analyze_media]
    study_tests[study_tests]
    implement_merge[implement_merge]
    update_tests[update_tests]
    assemble_diff[assemble_diff]
    analyze_media --> assemble_diff
    study_tests --> assemble_diff
    implement_merge --> assemble_diff
    analyze_media -.-> implement_merge
    study_tests -.-> implement_merge
    update_tests --> assemble_diff
    implement_merge -.-> update_tests
    study_tests -.-> update_tests
    style assemble_diff stroke-width:3px
```

### django__django-11019 - probe harness

**sequential** - 4 waves, max width 1

```mermaid
flowchart TD
    fix_css[fix_css]
    fix_js[fix_js]
    fix_merge[fix_merge]
    make_diff[make_diff]
    fix_css --> fix_js
    fix_js --> fix_merge
    fix_merge --> make_diff
    style make_diff stroke-width:3px
```

**parallel** - 2 waves, max width 3

```mermaid
flowchart TD
    fix_css[fix_css]
    fix_js[fix_js]
    fix_merge[fix_merge]
    make_diff[make_diff]
    fix_css --> make_diff
    fix_js --> make_diff
    fix_merge --> make_diff
    style make_diff stroke-width:3px
```

### django__django-11099 - probe harness

**sequential** - 3 waves, max width 1

```mermaid
flowchart TD
    fix_ascii[fix_ascii]
    fix_unicode[fix_unicode]
    make_diff[make_diff]
    fix_ascii --> fix_unicode
    fix_unicode --> make_diff
    style make_diff stroke-width:3px
```

**parallel** - 2 waves, max width 2

```mermaid
flowchart TD
    fix_ascii[fix_ascii]
    fix_unicode[fix_unicode]
    make_diff[make_diff]
    fix_ascii --> make_diff
    fix_unicode --> make_diff
    style make_diff stroke-width:3px
```

### django__django-11099 - probeordered harness

**parallel** - 3 waves, max width 1

```mermaid
flowchart TD
    fix_ascii[fix_ascii]
    fix_unicode[fix_unicode]
    make_diff[make_diff]
    fix_ascii --> fix_unicode
    fix_ascii --> make_diff
    fix_unicode --> make_diff
    style make_diff stroke-width:3px
```

### django__providing-args - probe harness

**sequential** - 5 waves, max width 1

```mermaid
flowchart TD
    t0_core_fix[t0_core_fix]
    t1_db_signals[t1_db_signals]
    t2_auth_signals[t2_auth_signals]
    t3_core_signals[t3_core_signals]
    make_diff[make_diff]
    t0_core_fix --> t1_db_signals
    t1_db_signals --> t2_auth_signals
    t2_auth_signals --> t3_core_signals
    t3_core_signals --> make_diff
    style make_diff stroke-width:3px
```

**parallel** - 3 waves, max width 3

```mermaid
flowchart TD
    t0_core_fix[t0_core_fix]
    t1_db_signals[t1_db_signals]
    t2_auth_signals[t2_auth_signals]
    t3_core_signals[t3_core_signals]
    make_diff[make_diff]
    t0_core_fix --> t1_db_signals
    t0_core_fix --> t2_auth_signals
    t0_core_fix --> t3_core_signals
    t0_core_fix --> make_diff
    t1_db_signals --> make_diff
    t2_auth_signals --> make_diff
    t3_core_signals --> make_diff
    style make_diff stroke-width:3px
```

### django__providing-args - probeordered harness

**parallel** - 4 waves, max width 2

```mermaid
flowchart TD
    t0_core_fix[t0_core_fix]
    t1_db_signals[t1_db_signals]
    t2_auth_signals[t2_auth_signals]
    t3_core_signals[t3_core_signals]
    make_diff[make_diff]
    t0_core_fix --> t1_db_signals
    t0_core_fix --> t2_auth_signals
    t1_db_signals --> t2_auth_signals
    t0_core_fix --> t3_core_signals
    t0_core_fix --> make_diff
    t1_db_signals --> make_diff
    t2_auth_signals --> make_diff
    t3_core_signals --> make_diff
    style make_diff stroke-width:3px
```

### scm__order-fulfillment - probe harness

**sequential** - 5 waves, max width 1

```mermaid
flowchart TD
    t0_intake[t0_intake]
    t1_allocate_urgent[t1_allocate_urgent]
    t2_allocate_standard[t2_allocate_standard]
    t3_dispatch_carrier[t3_dispatch_carrier]
    t4_audit_manifest[t4_audit_manifest]
    t0_intake --> t1_allocate_urgent
    t1_allocate_urgent --> t2_allocate_standard
    t2_allocate_standard --> t3_dispatch_carrier
    t3_dispatch_carrier --> t4_audit_manifest
    style t4_audit_manifest stroke-width:3px
```

**parallel** - 4 waves, max width 2

```mermaid
flowchart TD
    t0_intake[t0_intake]
    t1_allocate_urgent[t1_allocate_urgent]
    t2_allocate_standard[t2_allocate_standard]
    t3_dispatch_carrier[t3_dispatch_carrier]
    t4_audit_manifest[t4_audit_manifest]
    t0_intake --> t1_allocate_urgent
    t0_intake --> t2_allocate_standard
    t1_allocate_urgent --> t3_dispatch_carrier
    t0_intake --> t4_audit_manifest
    t1_allocate_urgent --> t4_audit_manifest
    t2_allocate_standard --> t4_audit_manifest
    t3_dispatch_carrier --> t4_audit_manifest
    style t4_audit_manifest stroke-width:3px
```

### scm__order-fulfillment - probeordered harness

**parallel** - 4 waves, max width 2

```mermaid
flowchart TD
    t0_intake[t0_intake]
    t1_allocate_urgent[t1_allocate_urgent]
    t2_allocate_standard[t2_allocate_standard]
    t3_dispatch_carrier[t3_dispatch_carrier]
    t4_audit_manifest[t4_audit_manifest]
    t0_intake --> t1_allocate_urgent
    t0_intake --> t2_allocate_standard
    t1_allocate_urgent --> t2_allocate_standard
    t1_allocate_urgent --> t3_dispatch_carrier
    t0_intake --> t4_audit_manifest
    t1_allocate_urgent --> t4_audit_manifest
    t2_allocate_standard --> t4_audit_manifest
    t3_dispatch_carrier --> t4_audit_manifest
    style t4_audit_manifest stroke-width:3px
```

<!-- TOPOLOGIES2:END -->

