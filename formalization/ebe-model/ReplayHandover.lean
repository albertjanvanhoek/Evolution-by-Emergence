import EbEModel.EventOrder

/-!
Emit deterministic rows for the Python cross-check. This file contains
no proof declarations. The Lean proofs are checked by HandoverAudit.
The frame_step theorem justifies storing three independent weights.
-/
open EbEModel EbEModel.Vortex EbEModel.Handover

private def mask (l : Lights) : Nat := l.1.toNat + 2*l.2.1.toNat + 4*l.2.2.toNat
private def lights (n : Nat) : Lights := (n.testBit 0, n.testBit 1, n.testBit 2)
private def row (r : Frame) : String := s!"{mask r.on},{r.ab},{r.ac},{r.bc}"

def main : IO Unit := do
  -- Five base-eight digits specify five consecutive input subsets.
  for i in [:32768] do
    let mut r := EbEModel.Vortex.zero
    for div in [4096,512,64,8,1] do r := frameStep 1 2 (lights (i/div)) r
    let initial := row r
    for _ in [:12] do r := frameStep 1 2 dark r
    IO.println s!"{i},{initial},{row r}"
  for g in [1,2] do
    let mut r := if g == 1 then observe prepared else observe EbEModel.Order.second
    for t in [:60001] do
      IO.println s!"{g},{t},{row r}"
      r := frameStep g 2 dark r
