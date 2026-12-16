import EbEModel

/-! Axiom audit: CI fails if any result below depends on `sorryAx`. -/

open EbEModel

#print axioms viable_iff
#print axioms slack_after_keeping
#print axioms self_financing_keeps_slack
#print axioms unfinanced_lowers_slack
#print axioms accessible_mono_budget
#print axioms route_transfer
#print axioms retention_preserves_access
#print axioms lower_cost_opens_at_some_budget
#print axioms no_opening_at_generous_budget
#print axioms paid_opening_needs_saving
#print axioms saving_over_upkeep_opens
#print axioms turn_keeps_reach_now
#print axioms routes_from_a
#print axioms witness_slack
#print axioms witness_lower_cost
#print axioms witness_tool_opens
#print axioms witness_dominates_b
#print axioms witness_turn
#print axioms witness_reachable_now
