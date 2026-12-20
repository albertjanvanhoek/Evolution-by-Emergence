import EbEModel
import EbEModel.ReturnMap
import EbEModel.FiniteActivity
import EbEModel.SplitTrigger
import EbEModel.TwoClocks
import EbEModel.LearnedClocks
import EbEModel.SecondLoss
import EbEModel.SecondLoss.Healing

/-! Axiom audit: CI fails if any result below depends on `sorryAx`. -/

open EbEModel

#print axioms active_next_iff
#print axioms together_strengthens
#print axioms together_forms_connection
#print axioms unused_fades
#print axioms fadeTimes_eq
#print axioms unused_for_long_vanishes
#print axioms run_unused_fades
#print axioms periodic_use_keeps_strength
#print axioms rare_use_fades
#print axioms drive_mono
#print axioms stronger_activates_at_least_as_much
#print axioms drive_split
#print axioms active_iff_input_covers
#print axioms stronger_needs_less_input
#print axioms total_zero
#print axioms quiet_network_needs_input
#print axioms held_node_stays_active
#print axioms loop_formed
#print axioms loop_remembers
#print axioms loop_without_history_quiet
#print axioms loop_same_input_now
#print axioms fan_emergent
#print axioms fan_strengthened
#print axioms fan_one_parent_suffices
#print axioms fan_less_input
#print axioms fading_gone

/- ThreeNodeVortex -/
#print axioms Vortex.realise
#print axioms Vortex.observe_state
#print axioms Vortex.coast_add
#print axioms Vortex.follow
#print axioms Vortex.state_ext
#print axioms Vortex.cycle_rows
#print axioms Vortex.cycle_period
#print axioms Vortex.cycle_phase
#print axioms Vortex.first_return
#print axioms Vortex.distinct_histories
#print axioms Vortex.renewal
#print axioms Vortex.opposite_turns
#print axioms Vortex.advance_coast
#print axioms Vortex.removal_ends_rotation
#print axioms Vortex.drift_rows
#print axioms Vortex.drift_return
#print axioms Vortex.recruits_iff
#print axioms Vortex.all_lit_forever
#print axioms Vortex.drift_tail
#print axioms Vortex.response_times
#print axioms Vortex.intervention

/- ReturnMap -/
#print axioms Vortex.full_lap
#print axioms Vortex.at_return
#print axioms Vortex.closed_regime
#print axioms Vortex.direct_regime
#print axioms Vortex.drift_regime
#print axioms Vortex.silent_regime
#print axioms Vortex.long_imitation

/- FiniteActivity -/
#print axioms FiniteActivity.safe_step
#print axioms FiniteActivity.safe_run
#print axioms FiniteActivity.clip_step
#print axioms FiniteActivity.clipping_exact
#print axioms FiniteActivity.periodic_clip
#print axioms FiniteActivity.periodic_activity
#print axioms FiniteActivity.split_weights
#print axioms FiniteActivity.growing_witness
#print axioms FiniteActivity.pair_loss
#print axioms EbEModel.FiniteActivity.above_cap_persists
#print axioms EbEModel.FiniteActivity.split_only_locked

/- TwoClocks -/
#print axioms TwoClocks.ticks_add
#print axioms TwoClocks.steps_seven
#print axioms TwoClocks.steps_two
#print axioms TwoClocks.together_mod
#print axioms TwoClocks.together_add_nine
#print axioms TwoClocks.step_all
#print axioms TwoClocks.ticks_from
#print axioms TwoClocks.cycle_of
#print axioms TwoClocks.cycle_seven
#print axioms TwoClocks.cycle_two
#print axioms TwoClocks.all_renew
#print axioms TwoClocks.dead_stays_dead
#print axioms TwoClocks.one_dies_at_seven
#print axioms TwoClocks.two_dies_at_seven
#print axioms TwoClocks.two_dies_at_two
#print axioms TwoClocks.one_dies_at_two
#print axioms TwoClocks.five_steps_not_enough
#print axioms TwoClocks.revived_for_ever

/- LearnedClocks -/
#print axioms LearnedClocks.lticks_add
#print axioms LearnedClocks.starts_unwired
#print axioms LearnedClocks.learns
#print axioms LearnedClocks.closes
#print axioms LearnedClocks.follow_rows
#print axioms LearnedClocks.learned_cycle
#print axioms LearnedClocks.both_rotate
#print axioms LearnedClocks.wired_one_to_one
#print axioms LearnedClocks.restored
#print axioms LearnedClocks.rows_on_cycle
#print axioms LearnedClocks.restored_for_ever
#print axioms LearnedClocks.blank_returns
#print axioms LearnedClocks.blank_dark
#print axioms LearnedClocks.blank_periodic
#print axioms LearnedClocks.blank_stays_dark

/- SecondLoss -/
#print axioms SecondLoss.starts
#print axioms SecondLoss.base_steps
#print axioms SecondLoss.first_steps
#print axioms SecondLoss.control_steps
#print axioms SecondLoss.failure_steps
#print axioms SecondLoss.rescue_steps
#print axioms SecondLoss.closes
#print axioms SecondLoss.spin_rows
#print axioms SecondLoss.silence_rows
#print axioms SecondLoss.learned_rows
#print axioms SecondLoss.matched
#print axioms SecondLoss.one_bit
#print axioms SecondLoss.walk_add
#print axioms SecondLoss.follow
#print axioms SecondLoss.loop_rows
#print axioms SecondLoss.before_loss
#print axioms SecondLoss.after_loss
#print axioms SecondLoss.one_to_one
#print axioms SecondLoss.preparation
#print axioms SecondLoss.probes
#print axioms SecondLoss.control_turns
#print axioms SecondLoss.second_silences
#print axioms SecondLoss.muted_turns
#print axioms SecondLoss.recovery_can_lose_repair

/- D101 review. Timing and local correction. -/
#print axioms SecondLoss.Healing.marker_rows
#print axioms SecondLoss.Healing.persistent_marker
#print axioms SecondLoss.Healing.quiet_on_cycle
#print axioms SecondLoss.Healing.repair_steps
#print axioms SecondLoss.Healing.repair_bounds
#print axioms SecondLoss.Healing.exact_rejoin
#print axioms SecondLoss.Healing.sustained_rejoin
#print axioms SecondLoss.Healing.matched_future
