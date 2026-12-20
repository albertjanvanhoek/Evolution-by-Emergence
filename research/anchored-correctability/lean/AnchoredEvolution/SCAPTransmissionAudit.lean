import AnchoredEvolution.SCAPTeaching

-- D111. All public theorems of the clock and handover development.

-- SCAPClock
#print axioms Anchored.SCAP.Clock.append_time
#print axioms Anchored.SCAP.Clock.local_limit
#print axioms Anchored.SCAP.Clock.every_solution_needs_a_route
#print axioms Anchored.SCAP.Clock.pool_local
#print axioms Anchored.SCAP.Clock.honest_survives
#print axioms Anchored.SCAP.Clock.retained
#print axioms Anchored.SCAP.Clock.backtrack
#print axioms Anchored.SCAP.Clock.pool_iff
#print axioms Anchored.SCAP.Clock.decoder
#print axioms Anchored.SCAP.Clock.pool_optimal
#print axioms Anchored.SCAP.Clock.active_exact
#print axioms Anchored.SCAP.Clock.active_repair
#print axioms Anchored.SCAP.Clock.scap_by_deadline

-- SCAPTransfer
#print axioms Anchored.SCAP.Clock.Cohort.passes
#print axioms Anchored.SCAP.Clock.Cohort.gain_iff
#print axioms Anchored.SCAP.Clock.Cohort.transfer_iff
#print axioms Anchored.SCAP.Clock.Cohort.teach
#print axioms Anchored.SCAP.Clock.Cohort.lineage
#print axioms Anchored.SCAP.Clock.Cohort.timed_correction
#print axioms Anchored.SCAP.Clock.Cohort.all_reporters_iff

-- SCAPRun
#print axioms Anchored.SCAP.Clock.waves
#print axioms Anchored.SCAP.Clock.review_run
#print axioms Anchored.SCAP.Clock.review_within
#print axioms Anchored.SCAP.Clock.pool_invariant
#print axioms Anchored.SCAP.Clock.finite_bound
#print axioms Anchored.SCAP.Clock.finite_scap

-- SCAPArchive
#print axioms Anchored.SCAP.Archive.connected
#print axioms Anchored.SCAP.Archive.on_time
#print axioms Anchored.SCAP.Archive.exact_links
#print axioms Anchored.SCAP.Archive.satisfies
#print axioms Anchored.SCAP.Archive.time_order
#print axioms Anchored.SCAP.Archive.crossing
#print axioms Anchored.SCAP.Archive.arrives
#print axioms Anchored.SCAP.Archive.known
#print axioms Anchored.SCAP.Archive.blind
#print axioms Anchored.SCAP.Archive.question_iff
#print axioms Anchored.SCAP.Archive.actual_answer_iff
#print axioms Anchored.SCAP.Archive.optimal_iff
#print axioms Anchored.SCAP.Archive.protocol_choice_iff
#print axioms Anchored.SCAP.Archive.pass_on
#print axioms Anchored.SCAP.Archive.inherits

-- SCAPStrategy
#print axioms Anchored.SCAP.Succession.delivered_iff
#print axioms Anchored.SCAP.Succession.copy_next
#print axioms Anchored.SCAP.Succession.teaching_next
#print axioms Anchored.SCAP.Succession.slot_bound
#print axioms Anchored.SCAP.Succession.growth_needs_transfer
#print axioms Anchored.SCAP.Succession.lower_cost
#print axioms Anchored.SCAP.Succession.copy_fits_iff
#print axioms Anchored.SCAP.Succession.maintain_iff
#print axioms Anchored.SCAP.Succession.transmit_fits_iff
#print axioms Anchored.SCAP.Succession.increase_iff
#print axioms Anchored.SCAP.Succession.hidden_option

-- SCAPLineage
#print axioms Anchored.SCAP.Succession.actual_review
#print axioms Anchored.SCAP.Succession.faithful_lineage
#print axioms Anchored.SCAP.Succession.rising_requires_teaching
#print axioms Anchored.SCAP.Succession.count_lower
#print axioms Anchored.SCAP.Succession.rising_possible
#print axioms Anchored.SCAP.Succession.covers_copying
#print axioms Anchored.SCAP.Succession.steady_history
#print axioms Anchored.SCAP.Succession.sustained_iff

-- SCAPExamples
#print axioms Anchored.SCAP.Succession.matched
#print axioms Anchored.SCAP.Succession.same_record
#print axioms Anchored.SCAP.Succession.same_file
#print axioms Anchored.SCAP.Succession.next_opportunity
#print axioms Anchored.SCAP.Succession.trained_grows
#print axioms Anchored.SCAP.Succession.lost_ceiling
#print axioms Anchored.SCAP.Succession.copy_forever
#print axioms Anchored.SCAP.Succession.restore_iff
#print axioms Anchored.SCAP.Succession.restore_and_grow_iff
#print axioms Anchored.SCAP.Succession.restarts
#print axioms Anchored.SCAP.Succession.deadline
#print axioms Anchored.SCAP.Succession.retest
#print axioms Anchored.SCAP.Succession.repair_example
#print axioms Anchored.SCAP.Succession.expanding_history
#print axioms Anchored.SCAP.Succession.accelerates
#print axioms Anchored.SCAP.Succession.growth_trace

-- SCAPTeaching
#print axioms Anchored.SCAP.Teaching.recreate_iff
#print axioms Anchored.SCAP.Teaching.recreate_from_review
#print axioms Anchored.SCAP.Teaching.answers_alone
#print axioms Anchored.SCAP.Teaching.two_attempts
#print axioms Anchored.SCAP.Teaching.reproduce
#print axioms Anchored.SCAP.Teaching.paid_relay
