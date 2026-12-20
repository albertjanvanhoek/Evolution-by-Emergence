import CumulativeAccessibility.ReflectiveDoubt

/-!
Run from formalization/cumulative-accessibility after building the module.
  lake env lean --run ../../research/reflective-doubt/Replay.lean
-/

open CumulativeAccessibility.ReflectiveDoubt
open Side

private def word : Option Bool → String
  | none => "abstain"
  | some true => "yes"
  | some false => "no"

private def showRoute (g : Gates) : String :=
  match select g with
  | some left => "left"
  | some right => "right"
  | none => "none"

private def casesToShow : List (String × Gates) :=
  let initial := enabled []
  let trial : Check := ⟨pair true false, false⟩
  [("No check", initial),
   ("Check no", revise initial trial),
   ("Check yes", revise initial {trial with outcome := true}),
   ("Check no, alarms suppressed", updateWith (fun _ _ => false) initial trial),
   ("Both say yes, check no", revise initial ⟨pair true true, false⟩)]

private def renderRow (row : String × Gates) : String :=
  let g := row.2
  let later := pair false true
  s!"{row.1} | {showRoute g} | {word (answer g later)}"

#guard casesToShow.map renderRow ==
  ["No check | left | no", "Check no | right | yes", "Check yes | left | no",
   "Check no, alarms suppressed | left | no", "Both say yes, check no | none | abstain"]

def main : IO Unit := do
  IO.println "First case (except last row) has left yes, right no. Later case has left no, right yes."
  IO.println "First intervention | Route retained for use | Later answer"
  for row in casesToShow do
    IO.println (renderRow row)
