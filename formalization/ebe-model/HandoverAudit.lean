import EbEModel.EventOrder

/-!
Axiom checks for D95, separate from the D93 audit.
The two finite-coordinate lemmas were private in FiniteActivity.
-/
open EbEModel

#print axioms FiniteActivity.fixed_value
#print axioms FiniteActivity.fixed_coords

/- ReturningStrength -/
#print axioms Returning.recurrent_forces_aperiodicity
#print axioms Returning.periodic_without_returns
#print axioms Returning.escape_iff
#print axioms Returning.bounded_periodic

/- Handover -/
#print axioms Handover.evolve_add
#print axioms Handover.own_update
#print axioms Handover.finite_read
#print axioms Handover.frame_step
#print axioms Handover.held
#print axioms Handover.overlap
#print axioms Handover.handover
#print axioms Handover.unit_balance
#print axioms Handover.faster_gain
#print axioms Handover.from_blank
#print axioms Handover.unit_step
#print axioms Handover.full_turn
#print axioms Handover.return_time
#print axioms Handover.delay
#print axioms Handover.each_link
#print axioms Handover.no_period

/- EventOrder -/
#print axioms Order.second_from_blank
#print axioms Order.first_entries
#print axioms Order.second_entries
#print axioms Order.one_overlap
#print axioms Order.first_clock
#print axioms Order.second_clock
#print axioms Order.many_between
#print axioms Order.first_observed
#print axioms Order.second_observed
#print axioms Order.event_order_aperiodic
