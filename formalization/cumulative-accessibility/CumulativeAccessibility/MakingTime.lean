/-!
# Een toekomst maken, een verleden maken

Lean 4.33.0 · zelfstandig bestand · controleer met `lean MakingTime.lean`

In beide richtingen opent een stap de mogelijkheid voor een volgende.
De vraag na afloop is telkens dezelfde. Wat blijft er overeind als de
maker ophoudt met ingrijpen?

* `Chain.cannot_skip` en `where_change_lands` beschrijven het maken.
* `autonomous_iff_invariant` beschrijft het voortbestaan na de overdracht.
* `defence_iff_no_handover` stelt dezelfde vraag aan een bouwwerk en een lezing.
* `defence_iff` karakteriseert wanneer een lezing steeds opnieuw ingrijpen
  vergt. `defence_iff_false` geeft de extra voorwaarden waaronder dit
  precies samenvalt met onjuistheid.
* `Ferry` werkt één gebeurtenis uit met een brug en twee lezingen.

Het model onderscheidt een betekenis van de feitelijke aanspraken die zij
meebrengt. Het zegt niets over de waarde van een betekenis, de bedoeling
van de maker of de gevoelde inspanning. De twee processen zijn idealisaties.
In de praktijk kunnen ze op elkaar terugwerken.
-/

namespace CumulativeAccessibility.MakingTime

/-! ## 1. Dezelfde vorm van opbouw -/

abbrev Step (S A : Type) := S → A → Option S

variable {S A : Type}

/-- Een stap kan mislukken. Daarna stopt de uitvoering. -/
def execute (f : Step S A) : S → List A → Option S
  | s, [] => some s
  | s, a :: rest => (f s a).bind fun u => execute f u rest

/-- De volgende stap kon vlak vóór de huidige nog niet worden gezet.
Dit is een lokale afhankelijkheid. Andere routes naar het doel mogen bestaan. -/
inductive Chain (f : Step S A) : S → List A → S → Prop
  | done (s) : Chain f s [] s
  | link {s u v a rest} (ok : f s a = some u)
      (opens : ∀ b bs, rest = b :: bs → f s b = none)
      (tail : Chain f u rest v) : Chain f s (a :: rest) v

variable {f : Step S A} {s u : S} {actions : List A}

theorem Chain.executes (h : Chain f s actions u) : execute f s actions = some u := by
  induction h with
  | done => rfl
  | link ok _ _ ih => simp only [execute, ok, Option.bind_some, ih]

/-- Laat één stap weg en probeer direct zijn opvolger. Dezelfde reeks loopt vast. -/
theorem Chain.cannot_skip {a b : A} {pre post : List A}
    (h : Chain f s (pre ++ a :: b :: post) u) :
    execute f s (pre ++ b :: post) = none := by
  induction pre generalizing s with
  | nil =>
    cases h with
    | link _ opens _ => simp [execute, opens b post rfl]
  | cons c pre ih =>
    cases h with
    | link ok _ tail => simp [execute, ok, ih tail]

theorem Chain.preserves {T : Type} (read : S → T)
    (fixed : ∀ x a y, f x a = some y → read y = read x)
    (h : Chain f s actions u) : read u = read s := by
  induction h with
  | done => rfl
  | link ok _ _ ih => exact ih.trans (fixed _ _ _ ok)

/-! ## 2. Waar de verandering terechtkomt

`event` is wat al gebeurd is. `world` is de veranderbare toestand nu.
`plan` en `reading` zijn twee onderscheiden delen van het wereldmodel.
De betekenis van de gebeurtenis kan veranderen terwijl de gebeurtenis vastligt.
-/

structure Scene (E P W R : Type) where
  event : E
  plan : P
  world : W
  reading : R

variable {E P W R B : Type}

def act (build : P → Step W A) : Step (Scene E P W R) A :=
  fun x a => (build x.plan x.world a).map fun w => { x with world := w }

def reread (revise : E → Step R B) : Step (Scene E P W R) B :=
  fun x b => (revise x.event x.reading b).map fun r => { x with reading := r }

/-- Twee trajecten vanuit hetzelfde vertrekpunt. Het plan is nog onvervuld.
Succes van de bouw en een nieuwe lezing zijn voorwaarden. Uit de stapregels
volgt welk deel veranderde en dat de herlezing het plan niet verwezenlijkte. -/
theorem where_change_lands {build : P → Step W A} {revise : E → Step R B}
    {x y z : Scene E P W R} {as : List A} {bs : List B}
    (realized : P → W → Prop)
    (missing : ¬ realized x.plan x.world)
    (future : Chain (act build) x as y) (built : realized x.plan y.world)
    (past : Chain (reread revise) x bs z) (newMeaning : z.reading ≠ x.reading) :
    (y.world ≠ x.world ∧ y.event = x.event ∧ y.plan = x.plan ∧ y.reading = x.reading) ∧
    (z.reading ≠ x.reading ∧ z.event = x.event ∧ z.plan = x.plan ∧ z.world = x.world) ∧
    ¬ realized z.plan z.world := by
  have hf := future.preserves (fun q => (q.event, q.plan, q.reading)) (by
    intro q a v h
    simp only [act, Option.map_eq_some_iff] at h
    obtain ⟨_, _, rfl⟩ := h
    rfl)
  have hp := past.preserves (fun q => (q.event, q.plan, q.world)) (by
    intro q b v h
    simp only [reread, Option.map_eq_some_iff] at h
    obtain ⟨_, _, rfl⟩ := h
    rfl)
  simp only [Prod.mk.injEq] at hf hp
  refine ⟨⟨?_, hf⟩, ⟨newMeaning, hp⟩, ?_⟩
  · intro eq
    exact missing (eq ▸ built)
  · rw [hp.2.1, hp.2.2]
    exact missing

/-! ## 3. De proef na het vertrek van de maker

Tijdstip nul markeert het einde van de opbouw. `next` bevat alles wat
zonder de maker doorgaat, ook de aanvoer van energie, onderhoud of
handelingen van anderen voor zover die in het model zitten. Een functie
legt één dynamiek vast.
-/

abbrev Dynamics (X : Type) := Nat → X → X

def orbit (next : Dynamics S) (x : S) : Nat → S
  | 0 => x
  | t + 1 => next t (orbit next x t)

def Autonomous (next : Dynamics S) (good : S → Prop) (x : S) : Prop :=
  ∀ t, good (orbit next x t)

/-- Precies dan is er een invariant die de gewenste eigenschap draagt.
De toestanden mogen veranderen. Voor de heenrichting volstaat de baan zelf. -/
theorem autonomous_iff_invariant (next : Dynamics S) (good : S → Prop) (x : S) :
    Autonomous next good x ↔
      ∃ I : Nat → S → Prop, I 0 x ∧
        (∀ t y, I t y → I (t+1) (next t y)) ∧ (∀ t y, I t y → good y) := by
  constructor
  · intro h
    refine ⟨fun t y => y = orbit next x t, rfl, ?_, ?_⟩
    · intro t y hy
      exact congrArg (next t) hy
    · intro t y hy
      exact hy.symm ▸ h t
  · rintro ⟨I, start, closed, enough⟩ t
    apply enough t
    induction t with
    | zero => exact start
    | succ t ih => exact closed t _ ih

/-- Elke baan die het resultaat ononderbroken bewaart, wijkt na elke
gekozen grens nog eens af van de dynamiek zonder ingrijpen. Dit is sterker
dan het mislukken van één overdracht vanuit één gekozen begintoestand. -/
def NeedsDefence (next : Dynamics S) (good : S → Prop) : Prop :=
  ∀ path : Nat → S, (∀ t, good (path t)) →
    ∀ cut, ∃ t, cut ≤ t ∧ path (t+1) ≠ next t (path t)

theorem Autonomous.no_defence {next : Dynamics S} {good : S → Prop} {x : S}
    (h : Autonomous next good x) : ¬ NeedsDefence next good := by
  intro need
  obtain ⟨_, _, change⟩ := need (orbit next x) h 0
  exact change rfl

/-- Verdediging blijft nodig precies als er geen enkel tijdstip en geen
enkele toestand is van waaruit het resultaat zelfstandig kan voortbestaan.
Tot de overdracht laten we vrije ingrepen toe. Bij een overdracht op
tijdstip `a` gaat de dynamiek verder met de invoer vanaf dat tijdstip. -/
theorem defence_iff_no_handover (next : Dynamics S) (good : S → Prop) :
    NeedsDefence next good ↔
      ∀ a x, ¬ Autonomous (fun i => next (a+i)) good x := by
  constructor
  · intro need a x free
    let tail := orbit (fun i => next (a+i)) x
    -- Tot aan a houden we x vast. Daarna laten we de dynamiek haar werk doen.
    obtain ⟨t, lo, diff⟩ := need (fun n => tail (n-a)) (fun n => free (n-a)) a
    apply diff
    change tail (t+1-a) = next t (tail (t-a))
    rw [show t+1-a = (t-a)+1 by omega]
    exact congrArg (fun i => next i (tail (t-a))) (Nat.add_sub_of_le lo)
  · intro never path keeps a
    apply Classical.byContradiction
    intro no
    apply never a (path a)
    intro i
    have eq : orbit (fun j => next (a+j)) (path a) i = path (a+i) := by
      induction i with
      | zero => rfl
      | succ i ih =>
        rw [orbit, ih, ← Nat.add_assoc]
        exact Eq.symm (Classical.byContradiction (fun bad => no ⟨a+i, Nat.le_add_right a i, bad⟩))
    rw [eq]
    exact keeps _

/-! ## 4. Wat een lezing moet kunnen verdragen

`H` is de ruimte van mogelijke toedrachten van één vaststaande gebeurtenis.
Eén daarvan is werkelijk gebeurd. Een lezing kan met meer dan één toedracht
verenigbaar zijn. Twee lezingen mogen dezelfde feitelijke inhoud hebben.

`obs t h` zegt dat toedracht `h` past bij het spoor dat op tijdstip `t`
beschikbaar komt. De standaardregel houdt alle eerdere beperkingen vast en
voegt de nieuwe toe. Hier geldt een spoor als een harde toets. Wie sporen
kan vergeten, opnieuw wegen of permanent buiten beeld houden, heeft een
andere dynamiek. Er wordt geen psychologische prijs per ingreep aangenomen.
-/

variable {H : Type}
abbrev Evidence (H : Type) := Nat → H → Prop

def update (obs : Evidence H) : Dynamics (H → Prop) :=
  fun t K h => K h ∧ obs t h

/-- Er is nog minstens één toedracht die de lezing kan dragen. Dit gaat
over de houdbaarheid van de lezing. Of iemand haar gelooft blijft open. -/
def Tenable (claim K : H → Prop) : Prop := ∃ h, claim h ∧ K h

/-- Alle sporen in het halfopen tijdvak [a, b) worden samen getoetst. -/
def window (obs : Evidence H) (a b : Nat) (h : H) : Prop :=
  ∀ i, a ≤ i → i < b → obs i h

theorem window_succ (obs : Evidence H) {a b : Nat} (hab : a ≤ b) :
    window obs a (b+1) = update obs b (window obs a b) := by
  funext h
  apply propext
  constructor
  · intro ok
    exact ⟨fun i lo hi => ok i lo (Nat.lt_succ_of_lt hi), ok b hab (Nat.lt_succ_self _)⟩
  · rintro ⟨prev, last⟩ i lo hi
    by_cases eq : i = b
    · exact eq.symm ▸ last
    · exact prev i lo (Nat.lt_of_le_of_ne (Nat.le_of_lt_succ hi) eq)

/-- Zelfs extra mogelijkheden schrappen helpt niet. Als de gezamenlijke
sporen een lezing uitsluiten en zij toch overeind blijft, dan heeft men
ergens een eerder afgevallen toedracht teruggehaald of een nieuwe toets
laten passeren die deze toedracht uitsluit. -/
theorem exclusion_forces_rescue {obs : Evidence H} {claim : H → Prop}
    {a b : Nat} (hab : a ≤ b) (excluded : ¬ Tenable claim (window obs a b))
    (path : Nat → H → Prop) (kept : Tenable claim (path b)) :
    ∃ t, a ≤ t ∧ t < b ∧ ∃ h, claim h ∧ path (t+1) h ∧ ¬ update obs t (path t) h := by
  obtain ⟨h, supports, still⟩ := kept
  apply Classical.byContradiction
  intro no
  apply excluded
  refine ⟨h, supports, ?_⟩
  have back : ∀ t, a ≤ t → t ≤ b → path t h → window obs a t h := by
    intro t lo
    induction lo with
    | refl =>
      intro _ _ i ai ia
      exact False.elim (Nat.not_lt_of_ge ai ia)
    | @step t atMost ih =>
      intro tb alive
      have normal : update obs t (path t) h := by
        apply Classical.byContradiction
        exact fun bad => no ⟨t, atMost, tb, h, supports, alive, bad⟩
      rw [window_succ obs atMost]
      exact ⟨ih (Nat.le_of_succ_le tb) normal.1, normal.2⟩
  exact back b hab (Nat.le_refl _) still

/-- Exact criterium. Na elke grens is er een eindig blok nieuwe sporen
dat ook zonder alle oudere sporen de lezing uitsluit. De voorwaarde
`coherent` eist dat de lezing op zichzelf mogelijk is. -/
theorem defence_iff (obs : Evidence H) (claim : H → Prop)
    (coherent : ∃ h, claim h) :
    NeedsDefence (update obs) (Tenable claim) ↔
      ∀ a, ∃ b, a < b ∧ ¬ Tenable claim (window obs a b) := by
  constructor
  · intro need a
    apply Classical.byContradiction
    intro no
    -- Zonder zo'n blok kan men bij a met alle mogelijkheden herbeginnen.
    have keeps : ∀ b, Tenable claim (window obs a b) := by
      intro b
      by_cases lt : a < b
      · exact Classical.byContradiction (fun bad => no ⟨b, lt, bad⟩)
      · obtain ⟨h, fits⟩ := coherent
        exact ⟨h, fits, fun i lo hi => False.elim (lt (Nat.lt_of_le_of_lt lo hi))⟩
    obtain ⟨t, lo, diff⟩ := need (window obs a) keeps a
    exact diff (window_succ obs lo)
  · intro blocks path kept a
    obtain ⟨b, lt, gone⟩ := blocks a
    obtain ⟨t, lo, _, h, _, stays, fails⟩ :=
      exclusion_forces_rescue (Nat.le_of_lt lt) gone path (kept b)
    refine ⟨t, lo, ?_⟩
    intro eq
    exact fails (eq ▸ stays)

/-- Eén vaste toedracht die alle toetsen doorstaat is voldoende. Dat kan
de werkelijke toedracht zijn of een alternatief dat niet te onderscheiden is. -/
theorem compatible_survives {obs : Evidence H} {claim K : H → Prop} {witness : H}
    (initial : K witness) (sound : ∀ t, obs t witness) (fits : claim witness) :
    Autonomous (update obs) (Tenable claim) K := by
  refine (autonomous_iff_invariant _ _ _).mpr ?_
  exact ⟨fun _ pool => pool witness, initial, fun t _ h => ⟨h, sound t⟩,
    fun _ _ h => ⟨witness, fits, h⟩⟩

/-- Eén beslissende waarneming op tijdstip nul. Wie haar verwerkt, verliest
de lezing al bij de eerste stap. Wie haar één keer negeert, krijgt daarna
geen tegenspraak meer. Dat toont waarom het tijdstip in de stelling telt. -/
private def oneTest : Evidence Bool := fun t h => t = 0 → h = true

example : ¬ Autonomous (update oneTest) (Tenable (· = false)) (fun _ => True) ∧
    ¬ NeedsDefence (update oneTest) (Tenable (· = false)) := by
  constructor
  · intro survive
    obtain ⟨h, rfl, _, pass⟩ := survive 1
    exact Bool.noConfusion (pass rfl)
  · intro need
    obtain ⟨_, _, gone⟩ := (defence_iff oneTest (· = false) ⟨false, rfl⟩).mp need 1
    exact gone ⟨false, rfl, fun i lo hi eq => by omega⟩

/-! ## 5. Wanneer valt de noodzaak van verdediging samen met onjuistheid?

Bij eindig veel kandidaat-toedrachten kunnen verschillende sporen
verschillende kandidaten uitsluiten. Neem een gemeenschappelijke eindtijd.
-/

private theorem common_deadline (obs : Evidence H) (claim : H → Prop) (a : Nat)
    (tested : ∀ h, claim h → ∃ t, a ≤ t ∧ ¬ obs t h) (xs : List H) :
    ∃ b, a < b ∧ ∀ h, h ∈ xs → claim h → ¬ window obs a b h := by
  induction xs with
  | nil => exact ⟨a+1, Nat.lt_succ_self _, by simp⟩
  | cons x xs ih =>
    obtain ⟨b, ab, rest⟩ := ih
    by_cases possible : claim x
    · obtain ⟨t, lo, fail⟩ := tested x possible
      refine ⟨max b (t+1), Nat.lt_of_lt_of_le ab (Nat.le_max_left _ _), ?_⟩
      intro h mem ok pass
      rcases List.mem_cons.mp mem with rfl | later
      · exact fail (pass t lo (Nat.le_max_right _ _))
      · exact rest h later ok (fun i l u => pass i l (Nat.lt_of_lt_of_le u (Nat.le_max_left _ _)))
    · refine ⟨b, ab, ?_⟩
      intro h mem ok
      rcases List.mem_cons.mp mem with rfl | later
      · exact False.elim (possible ok)
      · exact rest h later ok

/-- Een betrouwbare toets hoeft niet alles te onthullen. De extra aanname
`separates` eist dat elke onjuiste toedracht ook na elke grens opnieuw
wordt tegengesproken. Alleen de kandidaten van de lezing hoeven eindig te zijn. -/
theorem defence_iff_false (obs : Evidence H) (claim : H → Prop) (actual : H)
    (coherent : ∃ h, claim h) (finite : ∃ xs : List H, ∀ h, claim h → h ∈ xs)
    (sound : ∀ t, obs t actual)
    (separates : ∀ h, h ≠ actual → ∀ a, ∃ t, a ≤ t ∧ ¬ obs t h) :
    NeedsDefence (update obs) (Tenable claim) ↔ ¬ claim actual := by
  constructor
  · intro need fits
    exact (compatible_survives (K := fun _ => True) trivial sound fits).no_defence need
  · intro wrong
    apply (defence_iff obs claim coherent).mpr
    intro a
    obtain ⟨xs, covers⟩ := finite
    have tested : ∀ h, claim h → ∃ t, a ≤ t ∧ ¬ obs t h := by
      intro h ok
      exact separates h (fun eq => wrong (eq ▸ ok)) a
    obtain ⟨b, lt, all⟩ := common_deadline obs claim a tested xs
    exact ⟨b, lt, fun ⟨h, ok, pass⟩ => all h (covers h ok) ok pass⟩

/-! ## 6. Eén dag waarop de pont niet voer

Aan beide oevers wachtten mensen. De eerste lezing maakt van de stilstand
een vraagprobleem en vervolgens een toetsbare bewering. Minstens één oever
zou leeg zijn geweest. De tweede ziet in de stilstand de kwetsbaarheid van
de verbinding en vervolgens een aanleiding voor een brug.

De nieuwe betekenis kan het bouwen motiveren. Voor het leggen van het dek
zijn nog steeds landhoofden nodig.
-/

namespace Ferry

inductive Event | cancelled | sailed
inductive Plan | eastFirst | westFirst
inductive Site | bare | abutments | eastOpen | westOpen
inductive Reading | report | demand | emptyBank | vulnerability | reasonToBuild
inductive Work | layAbutments | installDeck
inductive Thought | blameDemand | inferEmptyBank | seeRisk | seeOpportunity

abbrev Situation := Scene Event Plan Site Reading

def build : Plan → Step Site Work
  | _, .bare, .layAbutments => some .abutments
  | .eastFirst, .abutments, .installDeck => some .eastOpen
  | .westFirst, .abutments, .installDeck => some .westOpen
  | _, _, _ => none

/-- De pijlen zijn mogelijke gedachtegangen. Ze zijn geen logische gevolgtrekkingen. -/
def interpret : Event → Step Reading Thought
  | .cancelled, .report, .blameDemand => some .demand
  | .cancelled, .demand, .inferEmptyBank => some .emptyBank
  | .cancelled, .report, .seeRisk => some .vulnerability
  | .cancelled, .vulnerability, .seeOpportunity => some .reasonToBuild
  | _, _, _ => none

def start : Situation := ⟨.cancelled, .eastFirst, .bare, .report⟩
def bridge : Situation := { start with world := .eastOpen }
def emptyStory : Situation := { start with reading := .emptyBank }
def turningPoint : Situation := { start with reading := .reasonToBuild }

theorem building : Chain (act build) start [.layAbutments, .installDeck] bridge := by
  refine .link (u := {start with world := .abutments}) rfl ?_ ?_
  · intro _ _ eq
    cases eq
    rfl
  · exact .link rfl (by intro _ _ eq; cases eq) (.done bridge)

theorem retelling : Chain (reread interpret) start [.blameDemand, .inferEmptyBank] emptyStory := by
  refine .link (u := {start with reading := .demand}) rfl ?_ ?_
  · intro _ _ eq
    cases eq
    rfl
  · exact .link rfl (by intro _ _ eq; cases eq) (.done emptyStory)

theorem revaluing : Chain (reread interpret) start [.seeRisk, .seeOpportunity] turningPoint := by
  refine .link (u := {start with reading := .vulnerability}) rfl ?_ ?_
  · intro _ _ eq
    cases eq
    rfl
  · exact .link rfl (by intro _ _ eq; cases eq) (.done turningPoint)

example : execute (act build) start [.installDeck] = none :=
  Chain.cannot_skip (pre := []) (post := []) (a := Work.layAbutments) (u := bridge) building

example : execute (reread interpret) start [.inferEmptyBank] = none :=
  Chain.cannot_skip (pre := []) (post := []) (a := Thought.blameDemand) (u := emptyStory) retelling

def usable : Site → Prop
  | .eastOpen | .westOpen => True
  | _ => False

/-- Het plan bepaalt in welke richting de brug als eerste opengaat.
Bij dezelfde rivier en dezelfde handelingen maakt de keuze verschil. -/
def commissioned : Plan → Site → Prop
  | .eastFirst, w => w = .eastOpen
  | .westFirst, w => w = .westOpen

theorem plan_matters :
    execute (build .eastFirst) .bare [.layAbutments, .installDeck] = some .eastOpen ∧
    execute (build .westFirst) .bare [.layAbutments, .installDeck] = some .westOpen :=
  ⟨rfl, rfl⟩

theorem same_start :
    bridge.world ≠ start.world ∧ emptyStory.event = start.event ∧
      ¬ commissioned emptyStory.plan emptyStory.world := by
  have h := where_change_lands commissioned (by intro eq; cases eq)
    building rfl retelling (by intro eq; cases eq)
  exact ⟨h.1.1, h.2.1.2.1, h.2.2⟩

/-- De brug heeft één rijstrook en een automatische regeling. Tijdens elke
ronde kan het verkeer in één richting oversteken. Stroom en onderhoud zijn
gegeven. Na opening telt de bruikbaarheid, ongeacht de richting. -/
def traffic : Dynamics Site
  | _, .eastOpen => .westOpen
  | _, .westOpen => .eastOpen
  | _, s => s

theorem after_departure : Autonomous traffic usable bridge.world := by
  refine (autonomous_iff_invariant _ _ _).mpr ⟨fun _ s => usable s, ?_, ?_, ?_⟩
  · trivial
  · intro t s h
    cases s <;> exact h
  · exact fun _ _ h => h

/-- Dezelfde bouw, maar nu gaat het dek na één ronde verloren.
Een geslaagd bouwtraject alleen garandeert geen voortbestaan. -/
theorem fragile : NeedsDefence (fun _ _ => Site.abutments) usable :=
  (defence_iff_no_handover _ _).mpr fun _ _ h => h 1

/-- Alleen de verdeling van wachtenden op die ene dag staat hier ter discussie. -/
structure History where
  west : Bool
  east : Bool

def actual : History := ⟨true, true⟩

/-- Feitelijke inhoud over de wachtenden. Een aanleiding zien voor de brug
legt op zichzelf geen beperking op aan de verdeling over de oevers. -/
def content : Reading → History → Prop
  | .emptyBank, h => h.west = false ∨ h.east = false
  | _, _ => True

def empty := content emptyStory.reading
def reason := content turningPoint.reading

/-- De waardering verandert zonder een nieuwe bewering over de wachtenden. -/
theorem new_meaning_same_facts :
    turningPoint.reading ≠ start.reading ∧ turningPoint.event = start.event ∧
    content turningPoint.reading = content start.reading :=
  ⟨(by intro eq; cases eq), rfl, rfl⟩

/-- Archiefbeelden van die dag worden afwisselend van west en oost getoond.
Het betreft steeds dezelfde gebeurtenis. De beelden hoeven niet onafhankelijk te zijn. -/
def archive : Evidence History :=
  fun t h => if t % 2 = 0 then h.west = true else h.east = true

theorem reliable (t : Nat) : archive t actual := by
  unfold archive
  split <;> rfl

theorem single_image (t : Nat) : Tenable empty (archive t) := by
  by_cases e : t % 2 = 0
  · exact ⟨⟨true, false⟩, Or.inr rfl, by simp [archive, e]⟩
  · exact ⟨⟨false, true⟩, Or.inl rfl, by simp [archive, e]⟩

theorem two_images (t : Nat) : ¬ Tenable empty (window archive t (t+2)) := by
  rintro ⟨h, hempty, ok⟩
  change h.west = false ∨ h.east = false at hempty
  have first := ok t (Nat.le_refl _) (by omega)
  have second := ok (t+1) (by omega) (by omega)
  by_cases e : t % 2 = 0
  · have o : (t+1) % 2 ≠ 0 := by omega
    simp [archive, e, o] at first second
    simp [first, second] at hempty
  · have z : (t+1) % 2 = 0 := by omega
    simp [archive, e, z] at first second
    simp [first, second] at hempty

/-- In ieder paar opeenvolgende rondes moet ten minste één ingreep
een anders uitgesloten toedracht redden als de lezing aan het eind nog staat. -/
theorem every_pair (path : Nat → History → Prop) (t : Nat)
    (kept : Tenable empty (path (t+2))) :
    ∃ i, t ≤ i ∧ i < t+2 ∧ ∃ h, empty h ∧ path (i+1) h ∧ ¬ update archive i (path i) h :=
  exclusion_forces_rescue (by omega) (two_images t) path kept

/-- Het verschil tussen de drie uitkomsten bij dezelfde gebeurtenis. -/
theorem three_outcomes :
    Autonomous traffic usable bridge.world ∧
    NeedsDefence (update archive) (Tenable empty) ∧
    Autonomous (update archive) (Tenable reason) (fun _ => True) := by
  refine ⟨after_departure, ?_, compatible_survives trivial reliable (by trivial)⟩
  have possible : ∃ h, empty h := ⟨⟨true, false⟩, Or.inr rfl⟩
  exact (defence_iff archive empty possible).mpr fun a => ⟨a+2, by omega, two_images a⟩

/-- Zelfs dezelfde onjuiste lezing kan zonder ingreep standhouden als
alleen de westoever te zien is. De oostelijke helft blijft dan ongetoetst. -/
def westOnly : Evidence History := fun _ h => h.west = true

theorem blind_spot :
    ¬ empty actual ∧ (∀ t, westOnly t actual) ∧
    Autonomous (update westOnly) (Tenable empty) (fun _ => True) := by
  refine ⟨?_, fun _ => rfl, ?_⟩
  · intro bad
    cases bad with
    | inl eq => cases eq
    | inr eq => cases eq
  · exact compatible_survives (witness := ⟨true, false⟩) trivial
      (fun _ => rfl) (Or.inr rfl)

/-- De ondergrens in `every_pair` is scherp. Begin met alle mogelijkheden.
Verwerk het eerste westbeeld en laat daarna alleen de eis over de westoever
staan. Dit wijkt precies op de oneven tijdstippen van de volledige toets af.
Een permanent filter kan al die afwijkingen veroorzaken. Hoe vaak iemand
bewust een beslissing neemt, valt daaruit dus niet af te leiden. -/
theorem sharp :
    ∃ path : Nat → History → Prop, path 0 = (fun _ => True) ∧
      (∀ t, Tenable empty (path t)) ∧
      ∀ t, (path (t+1) ≠ update archive t (path t) ↔ t % 2 = 1) := by
  let path : Nat → History → Prop := fun t h => t = 0 ∨ h.west = true
  refine ⟨path, ?_, ?_, ?_⟩
  · funext h
    simp [path]
  · exact fun _ => ⟨⟨true, false⟩, Or.inr rfl, Or.inr rfl⟩
  · intro t
    constructor
    · intro diff
      apply Classical.byContradiction
      intro notOdd
      have even : t % 2 = 0 := by omega
      apply diff
      funext h
      simp [path, update, archive, even]
      exact fun yes => Or.inr yes
    · intro odd eq
      have stays : path (t+1) ⟨true, false⟩ := Or.inr rfl
      rw [eq] at stays
      simp [update, archive, odd] at stays

end Ferry
end CumulativeAccessibility.MakingTime
