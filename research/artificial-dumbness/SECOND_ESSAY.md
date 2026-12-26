# Artificial Dumbness

*Why the breakthrough of intelligence is the recognition of its own fallibility*

*Second essay on the commission in [BRIEF.md](BRIEF.md), 26 December 2026. A candidate synthesis, not established results.*

> **How to read this.** An AI assistant drafted this essay from the brief, without having seen the [first essay](ESSAY.md) on the same brief. It is written in the first person because the brief invites that. Only the author's words quoted in the brief and in D122 of [DIALOGUE.md](../../DIALOGUE.md) are recorded as his. The rest awaits his reading. References marked † were not opened: what the essay says about them comes from general knowledge and is unverified. The [commentary](SECOND_ESSAY_COMMENTARY.md) says which claims are weakest and how far each source was read.

## Abstract

After twenty years of research I have one certainty left: I can always be wrong. This essay asks what follows if an intelligence organises itself around that. The argument turns on an awkward property of the knowledge that one is fallible. It has no address: it says that some of my beliefs are wrong and never says which. It is therefore useless as a belief and useful only as a principle of organisation, something to be built into arrangements that find the errors I cannot locate. I propose that training an intelligence adds two things, abilities and constraints on their use, and that a constraint is what a learner has found out about its own ways of being wrong. Constraints arise in nature without any recognition of fallibility. What recognition adds is the possibility of revising them. A small simulation shows two communities with identical records coming apart only when the world changes, and shows that the community best at correcting itself is also the easiest to deceive. I follow the consequences for cooperation, shared knowledge, ethics and artificial intelligence, and say where the argument is weakest. That we are fallible is ancient news. The proposal concerns what the news is for.

## One certainty

I have a new name for artificial intelligence: artificial dumbness. I mean it kindly, and I mean it first of all about myself. I have a PhD and some twenty years of research behind me, and they have left me with a single certainty, which is that I can always be wrong. It is my god, if you will. It explains what I am and it dictates my life. The dumbness, not the smartness. The breakthrough of intelligence, as I see it, is the realisation of how dumb we actually are.

The name, it turns out, is not new at all. Jean Lieber and colleagues used it in the title of a paper on how one might design a stupid system ([2024](https://doi.org/10.3233/aic-220322)), and others have proposed making AI safer by giving it some “artificial stupidity” on purpose ([Trazzi and Yampolskiy 2018](https://arxiv.org/abs/1808.03644)). So the first sentence of this essay contains its first mistake. I am keeping the name, with a meaning of my own.

I would like to build something on this certainty, so I should first do to it what I would do to anyone else’s, and see whether it holds.

It does not quite hold. To begin with, it is not my only one. Picture a room with three people in it, each completely certain of something the other two deny. I do not need to know who is right to know that at least two of them are wrong, and that the wrong ones feel exactly as sure as the right one, if there is a right one. I call this thought experiment the Room ([van Hoek 2026a](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/main/papers/the-room-learning-constitution)), and it is why I treat certainty as a fact about a person and never as a fact about the world. But look at what it rests on: claims that exclude each other cannot all be true. I am not prepared to be wrong about that, because without it the word “wrong” would mean nothing.

Then there is Augustine, who had an answer for the sceptics of his day: if I am mistaken, I am (*City of God*, XI.26). Something has to exist in order to be wrong. So my single certainty arrives with company. It brings along one law of logic and at least one fool.

Nor does “I can always be wrong” mean that everything I believe might be false. Seven is a prime number and could not have been otherwise. What can fail is me: my proof, or my memory of the proof. In 1879 Alfred Kempe published a proof that four colours are enough for any map. It was accepted for eleven years, until Percy Heawood found the hole in it. The theorem has since been proved and is true. Kempe’s proof of it was wrong all the same. Fallibility belongs to the one who believes, and it survives even where the thing believed could not be false.

So here is the claim as I would now defend it. However sure I feel about the world, the feeling guarantees nothing, and among the many things I believe some are almost certainly false.

The logician David Makinson gave the second half its classic form ([1965](https://doi.org/10.1093/analys/25.6.205)). An author checks every statement in a book and stands behind each of them. The same author, being sensible, writes in the preface that some mistakes no doubt remain. Each of these beliefs is reasonable, and they cannot all be true.

What strikes me is the odd kind of knowledge in that preface. It may be the most reliable sentence in the book, and the author can do nothing with it. It says there are errors and does not say on which page. If it did, they would have been corrected. The knowledge that I am fallible has no address.

Most of this essay follows from that. Ordinary knowledge tells me what to do: the bridge is out, so take the other road. Knowledge without an address cannot be used that way. I cannot correct “something”. I cannot even count on thinking harder, because the beliefs I would think with are among the suspects. What I can do is arrange matters so that the errors I cannot locate have a fair chance of being found, by the world or by somebody else, while it still helps to find them.

That step, from knowing to arranging, is where I would now put the breakthrough. The insight itself is old and cheap. Plato gave it to Socrates in the *Apology*, and Charles Sanders Peirce gave it the name *fallibilism* in the nineteenth century. My question is what it is for.

## Two lines and a ruler

![Two horizontal lines of equal length. Line A has arrowheads at its ends, line B has tails.](figures/mueller-lyer.svg)

*The Müller-Lyer illusion, first described in 1889. The two horizontal lines are equally long.*

Most people see line B as longer than line A. Put a ruler on the screen and they are equal. Now look again. B is still longer.

That drawing holds much of what I want to say about knowledge. There are the lines, which are what they are. There is my visual system’s account of them, which on Anil Seth’s description is the brain’s best guess at the causes of its signals (2021), and which is wrong here. There is the ruler. And there is the stubborn fact that learning the truth did not repair the seeing. My perception went on reporting the same error with the same confidence.

Every intelligence is in this position all the time. It receives signals, finds patterns in them, builds an account of what is out there and acts on the account. The account has to be selective. In my trade we build models of epidemics, and a good one leaves out nearly everything, including the reason you went to that birthday party.

Three things have to be kept apart, then. There is reality. There is one mind’s model of it. And there is the understanding that several minds hold between them and keep renegotiating, such as a science, a court’s findings or a family’s version of last Christmas. Everyone in the third can agree and everyone can be wrong.

### Six words that get swapped

The simplest epidemic model shows how the words I need come apart.

In that model there is a theorem. If everybody mixes with everybody at the same rate, the number of infected people falls once the share of susceptible people drops below a certain threshold. That is *logical certainty*. It is as solid as anything I know, and it is entirely about the model. It holds for every population that mixes in that way, and no population does.

That a certain share of a town carries antibodies is *empirical knowledge*: a claim about the world, supported by measurement and open to revision. That there is a seventy per cent chance of a peak before February is a *probabilistic prediction*. A peak in March does not refute it, although a long run of such forecasts can show that my seventy per cents come true too rarely. How sure I feel about my model is *confidence*, which is a fact about me. Comparing my forecasts with hospital admissions that had not yet happened when I made them is *external validation*. And what the virus did, in every house, whether or not anybody recorded it, is the *truth*.

The common mistakes are swaps between these six. A proof inside the model is offered as knowledge of the town. The most probable answer is taken for the true one, when it is only the most probable given a model that may itself be wrong.

Google Flu Trends made the swap in public. It estimated influenza from what people typed into a search engine, with vast amounts of data and an excellent fit to the past. In early 2013 it was reported to be predicting more than double the proportion of doctor visits for influenza-like illness that the American health authorities measured, and it had been too high in 100 of the 108 weeks since August 2011 ([Lazer et al. 2014](https://doi.org/10.1126/science.1248506)). Projecting forward from official figures that were three weeks old worked better. The clever model was corrected by a slow count of people visiting their doctors.

Would a far more powerful intelligence escape this? It would escape many of our mistakes. But its model would still be a model, made from the signals that happened to reach it, smaller than the world it describes and part of the world that changes when it acts. It would still need grounds for thinking that its account fits. And it would find new ways of being wrong. Before there was sequencing, nobody could be mistaken about the genome of a virus.

The ruler is no oracle either. It may be badly made. I can check it against another ruler, made elsewhere, and that one against a standard, and at every step I am trusting something. What this buys me is modest. An error now has to survive several checks that fail in different ways. That is why empirical learning is possible although every instrument is fallible, and the word “different” will turn out to carry most of the weight.

### The soldiers and the officer

Daniel Kahneman told a story that is the ruler again, spread over a career. As a young psychologist in the Israeli army he helped to select future officers by watching groups of soldiers solve a problem on an obstacle field. Then the results came in from the officer school. The team’s forecasts had been better than blind guesses, but not by much. The next group of candidates arrived, and the psychologists judged them just as before and felt nearly as sure. He called it the illusion of validity ([Kahneman and Tversky 1973](https://doi.org/10.1037/h0034747); Kahneman 2011).

They knew the truth about their method, and the knowledge did not reach the place where the judgments were made. This is the missing address again. A mind can hold the general fact that it is unreliable and still feel quite sure, case by case.

## Dumbness as a dimension

We praise intelligence for what it can do: know, remember, reason, predict, invent, act. Artificial dumbness is a name for another dimension, which is how well an intelligence handles the limits of all that. The paradox at its centre goes like this. The more intelligent I become, the better I should understand why I cannot unconditionally trust my own intelligence.

The word “should” is doing honest work there. Nothing guarantees it. Cleverness also makes a person better at defending what they already believe. So I treat ability and maturity as separate dimensions and do not assume that they rise together.

There is a ladder on this second dimension.

1. I know something.
2. I know that I may be wrong about it.
3. I am able to find out whether I am wrong.
4. I act in ways that preserve that ability.
5. I build things so that others can show me my errors.

The second rung is cheap. Anybody can say “I could be wrong”, and a language model can print it a thousand times. The third takes skill and instruments. On the fourth and fifth, an observation about knowledge turns into a way of organising, and that begins to cost something. I have to keep the raw data that might embarrass me. I have to give somebody the standing to tell me no, and then live with it.

In September 2011 the OPERA collaboration reported that neutrinos sent from CERN to the Gran Sasso laboratory seemed to arrive about 60 nanoseconds sooner than light would have. The analysis had been done blind. The stated significance was six sigma, where particle physicists usually ask for five before they claim a discovery. They had looked for the mistake and not found it. The paper did not announce the fall of relativity. It said: “We deliberately do not attempt any theoretical or phenomenological interpretation of the results” ([OPERA 2011](https://arxiv.org/abs/1109.4897v1)). The checking went on. It turned up an optical cable that was not properly connected and a clock that ran slightly fast ([OPERA 2012](https://doi.org/10.1007/JHEP10%282012%29093)). ICARUS, another detector fed by the same beam, found neutrinos arriving at the speed of light ([Antonello et al. 2012](https://doi.org/10.1016/j.physletb.2012.05.033)).

I like this story because nobody in it was stupid. They had a number, a very high level of confidence and an error without an address. So they published the anomaly, held back the conclusion and let others look.

Suppose now that A knows a great deal and cannot tell when it is wrong, while B knows less but notices its errors and repairs them. In today’s examination A wins. I would still call B the more mature, and I should say what I mean by that. Maturity in this sense is a forecast about how a mind will do when the examination changes. If it never changes, A may win for ever, and I would have no complaint. That qualification will come back with numbers attached.

None of this is a licence to dither. A doctor who cannot decide is one more hazard for the patient. What dumbness asks for is action that leaves a trace by which the action can be judged.

Biology has been climbing this ladder for a long time. Daniel Dennett sorted creatures by the way they try things out (1995). In the simplest kind an error kills the organism. Others try a behaviour and are taught by what follows. Others again try it in their heads first and, in the phrase Dennett takes from Karl Popper, let their hypotheses die in their stead. At the far end there is science, where errors are made in public so that others can help to find them. I read this as a history of moving the place where an error is discovered to somewhere cheaper. The last move takes it outside the skull.

## What training adds

Descriptions of training usually list gains: more knowledge, better predictions, sharper reasoning. I have come to think that this is half of it. My own attempt at a definition was that training an intelligence means “increasing layers of constraints on how it acts because it knows it is fundamentally uncertain”. I want to defend the first part of that sentence and correct the second.

### Nature’s version

The immune system got here first. T cells are made with receptors that are assembled largely at random, so that together they can recognise almost anything. That is a frightening amount of ability. At its busiest, the thymus of a mouse sees some fifty million candidates a day, and more than nine out of ten die there, because their receptors cannot work with the body’s own molecules at all. Of those that can, many that react too strongly to the body are killed, and some become regulatory cells, which hold others back ([Klein et al. 2014](https://doi.org/10.1038/nri3667)). What leaves the thymus can recognise far less than what entered it. It is also the only version you would want to have.

Engineers arrived at something similar from the other side. In the technique called dropout, a neural network is trained while a random part of it, often half, is switched off at every step (Srivastava et al. 2014). It is made dumber on purpose, and it does better on cases it has not seen.

### A constraint is something I learned about myself

Watch a child grow up. It discovers that it can act, then that its acts have consequences, and then, more slowly, that it can misread them. It finds out that other people know things it does not. With luck it learns to ask before some actions and to look back after others, to doubt its own ways of checking, and in the end to keep friends who will say so when it is wrong. Every one of these discoveries takes away something it would have done on impulse. Nobody calls that a loss. We call it growing up.

A scientist goes through it again at work. A student learns a technique and gains a power: she can fit the model. Some years later she can fit far better models, and there are many more conclusions she will not draw. There were only twelve patients. There was no control group. The participants were the kind of people who enjoy filling in questionnaires.

Her reluctance has nothing to do with timidity, because every refusal has a history. We blind our trials because people who knew the treatment saw what they hoped to see. We randomise because the doctor’s choice of patients fooled us. We write down the analysis in advance because, given enough freedom, we always find something. Every rule in a methods section is a scar. Douglas Allchin, who has worked out a whole philosophy of error in science, makes the same point: most of the norms of scientific method go back to particular encounters with particular kinds of mistake ([2025](https://doi.org/10.1093/9780197827703.003.0008)).

This suggests what a constraint is. A fact is something a learner has found out about the world. A constraint of this kind is something a learner has found out about itself: in situations like this one, I go wrong like that. It is knowledge with the knower as its subject, and it is kept in the one place where it can work, between the ability and the act.

It also repairs part of the problem I began with. Fallibility in general has no address. Once a particular error has been found, its type does. I still do not know what I am wrong about today, but I know where I usually trip.

That explains how becoming more constrained can make an intelligence more capable. A good constraint takes away some of what I could do this minute. If the moves it takes away are mostly the ones that ruin the experiment, the patient or other people’s trust, it adds to what I can do over a lifetime.

### Three orders of learning

*First-order learning* improves the contents and the abilities of the world model. *Second-order learning* improves the procedures and constraints by which that model is used, tested and revised. The distinction has a long pedigree. Gregory Bateson separated learning within a set of alternatives from learning that changes the set (1972). W. Ross Ashby described systems that change their own way of regulating when regulation fails (1960). Chris Argyris and Donald Schön called it double-loop learning in organisations (1978), and psychologists distinguish monitoring one’s own thinking from controlling it ([Nelson and Narens 1990](https://doi.org/10.1016/S0079-7421%2808%2960053-5)).

There is a third order as well, because rules age. It was long assumed that hardly anything could live in the acid of the stomach. As a constraint on interpretation this was sensible, since bacteria in a biopsy were probably contamination. It saved work until it began to hide the cause of most stomach ulcers. In 1984 Barry Marshall and Robin Warren reported bacteria in almost all of their patients with ulcers ([1984](https://doi.org/10.1016/s0140-6736%2884%2991816-6)). A maturing intelligence has to be able to make that kind of discovery about its own rules.

Does this go on for ever, with rules for revising the rules for revising the rules? In practice it stops when the next decision is due. In principle it needs no highest level that is certain, as long as the top answers to the same judge as the bottom, which is what happens next.

### Correcting the definition

The commission for this essay put my definition more carefully:

> The development of intelligence is the progressive acquisition of capacities and self-imposed constraints on their use, arising from the recognition of its own fundamental fallibility.

I see three things wrong with it.

The constraints do not arise from the recognition. The thymus recognises nothing about its own fallibility. Rats wait longer for a reward when their choice was more likely to be right, and neurons in their brains track that confidence ([Kepecs et al. 2008](https://doi.org/10.1038/nature07200)), but nobody supposes that a rat has a theory of its own limits. Constraint came first, by hundreds of millions of years.

They are mostly not self-imposed either. Children are told before they understand. Students are marked down. An AI system is trained by somebody else.

And “progressive acquisition” forgets that growing up includes dropping rules.

What, then, does recognition add, if evolution managed without it? I think it adds one thing, and that this is the centre of the essay. A constraint that nobody recognises as an answer to an error can only be changed from outside, by a death, a trainer or luck. The thymus cannot hold a meeting about its policy. A learner who understands a rule as an answer to a particular way of being wrong can ask whether it is still a good answer. It can take over a rule from somebody else’s mistake. And it can prepare for kinds of error it has not made yet. Recognition does not create constraints. It makes them open to revision, to sharing and to foresight.

So here is my revised proposal:

> An intelligence matures to the extent that it turns what it learns about its own ways of being wrong into constraints on how it concludes and acts, fitted to its uncertainty, its power and the stakes, and keeps those constraints, like its conclusions, open to correction.

This is a proposal about what to call mature. It says nothing about what intelligence is, and plenty of intelligence does very well without it. The word “fitted” matters as much as the word “constraints”. A scientist who never concludes anything has a perfect record and no results.

## Three communities

Imagine two communities that know exactly the same things today and have the same skills. One keeps contradictory evidence and lets it count. The other protects its conclusions. The thought experiment says that their futures differ although their present looks the same. For this essay it was turned into a small simulation, to see what the thought experiment leaves out.

Twenty observers measure some quantity, period after period. About one reading in seven is junk. Everybody has the same instruments and starts from the same belief. The communities differ in one rule.

- The *open* community averages in every reading.
- The *closed* community sets aside any reading that is too far from what it already believes, and forgets it.
- The *self-correcting* community uses exactly the same filter but keeps the rejected readings in a drawer. When more than half of all recent readings have ended up there, it opens the drawer and starts again from what it finds.

![Average error over time for the three communities. After the world changes, the self-correcting community recovers within three periods, the open one within ten, and the closed one stays far off. When most observers repeat one falsehood, the closed community barely moves and the self-correcting one adopts the falsehood.](figures/three-communities.svg)

*The community that corrects itself fastest is also the easiest to deceive. Simulation, average of 4,000 runs. Error is in units of one observer's ordinary measurement error. Code: [three_communities.py](simulation/three_communities.py); settings and limits are in the [commentary](SECOND_ESSAY_COMMENTARY.md#the-simulation).*

As long as the world stands still, filtering is a good idea. The two communities that filter have an average error of 0.08, against 0.30 for the open one. They are also identical. Their beliefs agree in every period to the last decimal, because the drawer is never opened. No study of their knowledge, their skill or their track record could tell them apart.

Then the world moves. The closed community goes on discarding the truth as a measurement error. After twenty periods half of the closed communities are still badly wrong. The self-correcting ones open the drawer and are back on course within three periods.

That much is close to being built in. The right-hand panel is less comfortable. There the world stays where it is, and six out of ten observers begin to report the same falsehood. The closed community hardly notices. The self-correcting community opens its drawer, finds a large and consistent body of contrary evidence, and converts to the lie. The virtue that saved it on the left is what ruins it on the right.

None of the three rules is best in all of these worlds. And from the inside the two panels look the same, because in both of them most of the readings have moved together. The amount of disagreement does not separate them. What separates them is whether the dissenters got there independently, and that cannot be read off the numbers. You have to know how the observers are connected.

A toy like this proves nothing about real communities. It does show that openness to correction is not enough. A mature intelligence also has to know where its corrections come from.

## A god that forbids me to be god

I called my certainty a god. I do not mean a supernatural being, and I am not founding a church. I mean something that stands above my other commitments and to which they have to answer. What is peculiar about this one is its demand. Most gods ask me to believe something in particular. This one has a single commandment, and it is addressed to whoever is holding the tablets. A phrase that came up in the conversation behind this essay says it best: my god, paradoxically, is the impossibility of being god.

There is a difference between being committed to a belief and being committed to finding out whether it is wrong. The second commitment can outlive almost any particular belief. A scientist can give up her theory on Friday and still be the person she was on Monday. I suspect that this is what many people want when they look for something certain: a thing that stays when the rest moves. A way of proceeding can do that job without freezing a picture of the world.

Philosophers were here before me. Peirce wanted one sentence written on every wall of the city of philosophy: “Do not block the way of inquiry” (*Collected Papers*, 1.135). That is my principle, more than a century early. Karl Popper built a philosophy on it (1959), and his student William Bartley tried to complete it by holding everything open to criticism, including the policy of holding everything open (1962). His critics found a trap in that ([Watkins 1969](https://doi.org/10.1017/s0031819100024062)). If I say that everything can be criticised, every criticism of that claim is one more example of it. It seems, then, that at least one claim cannot be criticised after all. The debate has not ended. I take a warning from it. “I can always be wrong”, once declared immune, is one more dogma, with me as its priest.

Discovarianism, my own half-playful project, states the principle like this ([van Hoek 2026b](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/Individual_essays/No-god-in-the-system.md)):

> Everything may be changed, except the capacity of everyone to change it again.

The difficulty stands in plain sight: “everything, except”. Constitutions know it well. The German Basic Law can be amended, but Article 79(3) puts human dignity and the democratic order beyond any amendment. Can such an exception be justified without being made holy?

I think there is an argument, and it falls short of a proof. Suppose the rule is a mistake and we keep it. We remain able to discover that and to argue about it. Suppose instead that we drop the rule and that this is the mistake. Then we may have lost the means of discovering it. The two errors are not symmetrical, because one of them can still be found later. That is a reason to guard this rule more carefully than others, which is less than being certain of it. It is a commitment for those who want to go on learning. It is not a law of nature.

Does the rule demand that every decision can be undone? It cannot. A forest cannot be unburned, and every life is a row of doors that open one way. What the rule protects is the ability to answer for what was done: to see its effects, to say so, to repair what can be repaired and to act differently next time. Irreversibility is then a reason to ask for more evidence beforehand. Economists have shown that if an act cannot be undone and more information is on its way, keeping the option open has a value of its own, even for somebody who does not mind risk ([Arrow and Fisher 1974](https://doi.org/10.2307/1883074)). It is not a veto. Waiting can be irreversible too, and in a growing epidemic it usually is.

Other questions stay open. Who counts as “everyone”, when the unborn cannot object yet? What about people who use their capacity to abolish that of others? No wording will settle such cases, and I would distrust one that claimed to.

## Why one mind is not enough

If the trouble is errors I cannot locate, could I not simply look harder? Reflection does a great deal. I can redo my sums, run an argument backwards and imagine an opponent. But the opponent I imagine is made of what I already have. I cannot count on noticing what my own way of looking leaves out.

So I need others not merely as sources of knowledge, but as independent structures capable of revealing what my own organisation prevents me from seeing.

### A thousand advisers

How much do the others help? A piece of arithmetic deserves to be better known here. Take a thousand advisers who are equally good, and let their errors be slightly alike, with a correlation of 0.1. Average their advice and you do not get the wisdom of a thousand. You get what fewer than ten independent advisers would have given you, and a million more would not take you past ten (the general result is in [Clemen and Winkler 1985](https://doi.org/10.1287/opre.33.2.427)). A thousand copies of one mind are worth one.

People make themselves alike without trying. In one experiment 144 participants answered factual questions and could then see one another’s answers. Their estimates moved closer together without the group getting more accurate, and their confidence went up ([Lorenz et al. 2011](https://doi.org/10.1073/pnas.1008636108)). Cooperating in the most natural way had used up what made the cooperation valuable.

Numbers are therefore not the point, and neither is friendliness. An organisation of thousands can be a single mind if what reaches the top is what the top likes to hear. I would expect trouble above all where the same office decides what is true and also decides which objections count. It has arranged to be the last to know. Centres are not the villain here. A centre can enforce a good standard or call an emergency faster than any network. The question to ask of it is whether anything outside it is able to show that it is wrong.

### What correction needs

Helen Longino set out four conditions under which criticism makes a scientific community more objective: places for criticism, uptake of it, shared standards, and a tempered equality of intellectual authority (1990, 2002). My list overlaps with hers.

- **Shared evidence.** There is something both sides can inspect and neither side controls.
- **Difference.** Other instruments, other training and other interests, so that errors do not coincide.
- **Standing.** Somebody with less power can object, and the objection can change something.
- **A procedure.** It is agreed beforehand how a disagreement will be tested, and it is possible to go on working together while it stays unresolved.
- **Reciprocity.** Whoever corrects can be corrected.

The fourth deserves a closer look. When you say one thing and I say the opposite, we can both push. Or we can leave the claim where it is and ask what would show either of us to be wrong. We do not have to agree about the answer. We only have to agree about the test. Kahneman did this with his critics and called it adversarial collaboration: the opponents design the decisive experiment together ([Mellers, Hertwig and Kahneman 2001](https://doi.org/10.1111/1467-9280.00350)).

Not every objection is a gift. The useful kind would have been different if the facts had been different. Misinformation fails that test although its carrier may be sincere. Manipulation avoids it, by changing what I believe along a route that would work just as well if the claim were false. Arbitrary opposition ignores it. A smoke alarm that never stops is as useless as one that never starts. I like this test because it asks nothing about tone or motive, which are easy to misread.

And others are fallible too. Being corrected is not the same as obeying. What I take over from you has to pass the same checks as what I thought of myself, and the right-hand panel of the figure shows what happens to those who forget that.

## The commons

Put those conditions in place, keep them up for a few centuries, and you get something like science. Scientific knowledge does not sit in the heads of scientists. It lives in an arrangement of observations, methods, records, journals, habits of criticism and classrooms in which all of this is handed on. I call that arrangement the epistemic commons, in the line of Elinor Ostrom, who showed that communities can keep up a shared resource without selling it off or handing it to a central authority, provided that they can adapt their own rules, watch one another and settle conflicts cheaply (1990; Hess and Ostrom 2007).

How would you tell whether such a commons is healthy? The obvious measure is how much it knows. I would rather ask how its errors are found. Take a mistake that enters the literature today. How long will it take before somebody notices? Who is able to notice, and what will it cost them to say so? Once it has been said, does anything change?

An epidemiologist will recognise this. It is a surveillance system, and the disease is being wrong. The analogy brings a useful warning with it. In surveillance a low number of cases can mean that people are healthy, and it can mean that nobody is testing. A field without retractions or failed replications deserves the same suspicion.

In 2015 a large collaboration published its repetitions of 100 studies in psychology. Of the original studies, 97 per cent had reported a statistically significant result. Of the repetitions, 36 per cent did ([Open Science Collaboration 2015](https://doi.org/10.1126/science.aac4716)). This is usually told as a story of failure. As surveillance it is also a system finding out something about itself. But it did not happen by itself. Science corrects itself when somebody does the correcting, and careers have rarely rewarded that ([Ioannidis 2012](https://doi.org/10.1177/1745691612464056)).

It helps to separate protecting a conclusion from protecting the procedures by which conclusions can be revised. Sometimes a conclusion does need protection. A vaccination programme cannot be reopened every morning, and joint action needs things to be settled for now. The danger begins when “settled for now” loses its last two words. What a society should guard most carefully is the set of routes by which a question can be reopened: the archive, the independent measurement, the right to ask, and the person who keeps the drawer.

This essay belongs to a wider research programme, *Evolution by Emergence* ([van Hoek 2026c](https://doi.org/10.5281/zenodo.15207807)). Its general idea is that what a system can do depends on how its parts are organised and connected, whether the parts are cells, scientists or computer programs. It describes itself as a candidate theory and not an established law. Among its machine-checked results is a small one that fits here: once the last route that could reveal an error has been closed, the error is sealed. That is close to being a definition, as the programme itself says of such results, and it is no evidence about any real institution. It does tell you where to look.

## From knowing to owing

In August 1650 Oliver Cromwell wrote to the Church of Scotland: “I beseech you, in the bowels of Christ, think it possible you may be mistaken.” Statisticians have named a rule after him. Never give a claim about the world a probability of exactly zero or exactly one, because under Bayes’s theorem no evidence can move it afterwards (Lindley 1985). A mind that is certain in that sense has not arrived at the truth. It has stopped being able to learn about it.

It is a wonderful sentence, and it was addressed to the other side. A month later Cromwell beat the Scots at Dunbar. The battle settled which army was better.

Three things need to be kept apart here. Correction gives me a reason and leaves the change of mind to me. Coercion changes what I do without passing through what I think. Domination is a standing arrangement in which somebody can do that to me whenever they like and I have no way to answer. A fallibilist has a complaint against coercion that has nothing to do with kindness, which is that it destroys information. Once I have made you agree, your agreement tells me nothing.

John Stuart Mill saw most of this in 1859: “All silencing of discussion is an assumption of infallibility.” If I suppress your ability to observe, to speak or to object, I may be destroying the one instrument that could have shown me my mistake. Because errors have no address, I will not know that I have done so. Maintaining your capacity to learn, and to correct me, is therefore part of maintaining my own. That gives reciprocity an epistemic footing. I would even offer it as a description of adulthood: understanding that other people’s ability to correct me is not only their concern.

This argument becomes dangerous if it is allowed to run on, so it needs limits.

**People are not instruments.** If your worth came from your usefulness in correcting me, then a newborn child, or somebody with advanced dementia, would have none. That conclusion is false, and I am surer of that than of any step in this essay. So the argument supports some duties and cannot be the foundation of all of them.

**It speaks to those who want to learn.** It shows such a person what they are committed to. To somebody who does not care about being wrong it offers rather little.

**Nobody has to stay in the room.** Openness is owed to reasons, and not to every person at every hour. A demand that accepts no answer, or a “correction” that works by wearing you down, may be refused, and leaving is allowed. I may close the door on a person. What I should not do is weld the question shut.

**Fallible is not incompetent.** “You may be mistaken” has a long history of being said in one direction only, by people who did not consider it of themselves. It holds for everybody in the room, or it is a weapon.

## Machines

Back to the machines whose name I have been making fun of.

Some precision first. A language model computes probabilities for the next piece of text. That is not the probability that what it says is true. When it writes “I am not sure”, it has produced a sentence, and whether anything in the system corresponds to being unsure has to be found out by testing it. I will talk about what such systems do. Whether there is anybody home is a different question, and nothing below depends on the answer.

### Told and untold

There is something to work with. In a suitable format, large models can estimate fairly well whether their own answers are right ([Kadavath et al. 2022](https://arxiv.org/abs/2207.05221)). In a recent study one model improved from 75.5 to 79.2 per cent correct by checking its own factual answers without outside help. It also approved 68 per cent of the answers it had got wrong ([Kumaran et al. 2026](https://arxiv.org/abs/2604.22271)).

Reasoning is harder. When Jie Huang and colleagues asked models to review their own solutions without any outside help, the results mostly got worse. The model that started best fell from 95.5 to 89.0 per cent on a set of school mathematics problems after two rounds of reflection. When the correct answers were used to decide which solutions needed another try, results went up ([Huang et al. 2024](https://arxiv.org/abs/2310.01798)). The authors rightly refuse to call that self-correction. For my purpose it is telling all the same. Given the address of the error, the models could often repair it. What they lacked was the address.

A preprint from this year comes even closer to the soldiers on the obstacle field. Sixteen models were shown their own scores, including how badly they did on certain kinds of task. The rate at which they confidently went ahead and failed on those tasks did not change: 0.600 before, 0.605 after. An explicit instruction about what to do with the scores helped somewhat (0.514). When an outside mechanism used the same scores to take the tasks away from them, the rate fell to 0.143 ([Wang 2026](https://arxiv.org/abs/2604.19809)). Part of that last drop is true by construction, since a task that has been taken away can no longer be failed, and this is one unreviewed study by one author. The first half is striking enough. Being told made no difference.

Meanwhile we have been training in the other direction. Most tests give no credit for “I don’t know”, so a system that is optimised for tests learns to guess ([Kalai et al. 2025](https://arxiv.org/abs/2509.04664)). We have been raising examination candidates.

### Where the constraints sit

Much of what I am describing already has a name in the field. Calibration is the second rung of the ladder with numbers on it. Research on machine metacognition is about the third. Active learning, in which a system picks the questions whose answers would teach it most, is curiosity aimed at one’s own ignorance. Corrigibility, not resisting correction, belongs to the fourth. What I would add is the fifth, and the warning that these rungs are not reached simply by climbing the ladder of capability.

It also matters where a constraint sits, because the four places fail in different ways.

| Where | For example | What it can do | How it fails |
| --- | --- | --- | --- |
| Training | Learned caution, learned confidence | Works everywhere at once, at no extra cost | Hard to inspect; may not hold in unfamiliar situations |
| Use | Instructions, a second look, several attempts compared | Quick to change | Shares the blind spots of the model that does the looking |
| Outside checks | Tests, measurements, proof checkers | Fails differently from the model | Only checks what somebody thought of checking |
| The organisation around it | Who may deploy it, object to it or switch it off | Can revise the other three | Can be captured, hurried or ignored |

The third row has a lovely example. An AI system can now write a long mathematical proof and hand it to a proof checker, a small and simple program that goes through every step. The checker is far dumber than the model, and that is exactly why we trust it. It is artificial dumbness in the literal sense, doing honest work. It also has the limit that my epidemic theorem had. It can establish that the proof is correct. Whether the statement that was proved is the question we had in mind is something that no checker inside the system can tell us.

### Alignment is not obedience

An AI that never doubts itself is a problem. An AI that never doubts me is the same problem with my name on it. The authority is fallible too.

The formal result closest to my definition is the off-switch game ([Hadfield-Menell et al. 2017](https://arxiv.org/abs/1611.08219)). A machine that is unsure what a person really wants has a reason to let that person switch it off, because the person’s decision tells it something. The constraint grows out of the uncertainty, just as I had it. But the same mathematics has a sting. As the machine’s uncertainty shrinks to nothing, so does its reason to listen. The result also needs the person’s choices to be a decent guide to what the person wants. Deference that rests on uncertainty runs out when the uncertainty does. For that reason I would not rest everything on what the machine believes about itself.

What I would look for is an arrangement in which people and machines can catch one another’s errors, and in which the power to decide never includes the power to decide that nobody may check. Difference will be scarce there. In a study of more than 350 language models, pairs of models that were both wrong on one benchmark chose the same wrong answer 60 per cent of the time, where chance would give about a third, and the more accurate models were more alike in their errors ([Kim et al. 2025](https://arxiv.org/abs/2506.07962)). A committee of such models is smaller than it looks. If all of us consult the same few of them, the same may become true of us.

## Where this may be wrong

I have already given up some ground. Fallibility is not my only certainty. Plenty of intelligence works without recognising it. Other minds can multiply errors. External checks can fail. Here are the objections that still worry me.

**“Intelligence grows by breaking rules.”** Curiosity, play and most great discoveries broke something. My answer is that constraints on guessing differ from constraints on accepting. One can afford to be wild at one end because one is strict at the other. The answer is not clean, though. With the stomach bacteria, a strict rule about accepting had quietly become a rule about where to look. An intelligence that piles up rules and never retires one will grind to a halt, so “open to correction” has to carry as much weight in my definition as “constraints” does.

**“You cannot wait until you are sure.”** You cannot, and I do not ask it. How much evidence an act needs depends on what it costs to be wrong, what it costs to wait, and whether I will be able to see the result and respond. Something cheap and reversible needs hardly any, so try it. Something costly and final needs a lot, unless delay costs even more. Herbert Simon pointed out that a limited mind does well to stop searching when an option is good enough ([1955](https://doi.org/10.2307/1884852)). Used like this, uncertainty is no brake. It tells me how to act: start small, attach a measurement, and keep a way back where there is one.

**“Procedures that protect truth end up protecting people.”** They do. Peer review can keep out a rival, and “more research is needed” can be a way of never hearing the answer. I know of no procedure that is immune. A useful question about any rule is which errors it has caught lately, and whether it was ever turned on the people who run it. A method that never inconveniences its owner is probably a wall.

**“This is fallibilism with a new hat.”** Most of the ingredients are in Peirce, Popper, Ashby, Bateson and Longino, and I would be embarrassed if they were not. The search for earlier versions, made after the first draft was finished, turned up closer relatives. Allchin had the scars. Vladisav Jovanovic has defined intelligence as the capacity to stay revisable under constraint ([2026](https://doi.org/10.5281/zenodo.19892778)). And in August Douglas Blanchette published an essay, *Don’t Break the Loop*, which asks almost the same question as this one and, to judge from its long abstract, reaches much of what I say about independence and about keeping correction possible ([2026](https://doi.org/10.5281/zenodo.22047692)). What I still offer as possibly new is therefore narrower. One part is the missing address, as the reason why fallibility has to become organisation. The other is the claim that recognition does not create constraints but opens them to revision. If you know an earlier source for either, please send it to me. That would be the principle at work.

**“Your definition cannot lose.”** This one worries me most. If maturity is defined as handling one’s errors well, then of course the mature do better at handling their errors. A definition cannot be wrong, but it can be useless. Mine is useless if maturity in this sense predicts nothing that ability does not already predict, or if systems with good error correction and no representation of their own fallibility do just as well in every kind of world. In the second case recognition would be decoration, and the heart of this essay would be mistaken. Both can be tested.

## What could be tested

A model for testing this has to keep seven things apart that are easily run together: what an intelligence can do, its model of the world, its confidence in that model, the actions open to it, the constraints on those actions, its access to independent evidence, and its capacity to revise both the model and the constraints. With those separated, the argument makes claims that could turn out false.

| Claim | What would count against it |
| --- | --- |
| Agents with equal ability and different correction procedures perform alike until conditions change, and then come apart | Performance before the change predicts performance after it as well as the procedures do |
| Accurate information about one’s own error rate changes behaviour less than a change in the procedure that uses this information | Telling people or machines their error rate works just as well |
| Beyond a point that can be calculated, a less accurate adviser who fails differently is worth more than a better one who fails alike | Accuracy matters more than independence at every group size |
| The best strength of a constraint rises with uncertainty and stakes and falls as reliable evidence accumulates | One fixed strength does as well across all conditions |
| Where one office decides and also judges the objections, its errors take longer to surface; a centre with an independent audit does not have this problem | Time to discovery is unrelated to who judges the objections |
| A system that can revise its own constraints stays stable only if it revises them more slowly than its beliefs | Equal speeds do no harm |

The first and the fourth could be studied in simulation, in animals and in machines. The second could be tried in any hospital that keeps records of its diagnoses. For the third the mathematics exists and the measurements are scarce. The last is a guess.

## Realising

The argument is short once the examples are taken away. Fallibility creates a need for correction. Correction needs evidence, other minds that fail differently, and procedures. These have to be kept up, and keeping them up takes organisation. Out of that organisation come abilities that none of its members had alone. This is how dumbness, taken seriously, can add up to intelligence.

We usually picture the future of intelligence as an increase in what it can do. I would like to picture it also as a growing understanding of when, how and under what conditions to do it. Perhaps we should stop aspiring to build an intelligence that knows everything, and instead aspire to build one that never loses its capacity to discover that it is wrong. “Never” is too strong, of course. Nothing can promise that from the inside. Such an intelligence would need others to keep it that way, as I do.

I began by saying that the breakthrough of intelligence is the realisation of how dumb we actually are. I still think so, but my own language makes me look at the sentence again. In Dutch the word splits in two. *Zich realiseren* means to become aware of something. The *zich* is the reflexive, “oneself”. Purists were already grumbling about the expression in the 1940s, as an import from English ([Onze Taal 1948](https://dbnl.org/tekst/_taa014194801_01/_taa014194801_01_0178.php)). *Realiseren* without the *zich* means to make something real: to build it.

Becoming aware is the easier half. Socrates managed it, and most of us manage it on a good day. The second half is the work. It means keeping the drawer, paying for the second ruler and giving somebody the standing to say no.

The breakthrough of intelligence is the realisation of its own dumbness: first with the *zich*, and then without.

## How this essay was made

The personal statements and the central conviction are mine. The text was drafted by an AI model from my written commission, which asked it to challenge me and not to agree by default. The corrections to my definition, the simulation with its uncomfortable second panel and the discovery that my new name was already taken came out of that. Which errors remain, neither of us can say.

## References

† Not opened; see the note at the top. For works with a DOI, the bibliographic record was checked.

- Allchin, D. (2025). Managing error. In *Toward a Philosophy of Error in Science* (pp. 229–258). Oxford University Press. [doi:10.1093/9780197827703.003.0008](https://doi.org/10.1093/9780197827703.003.0008)

- Antonello, M., et al. (ICARUS collaboration) (2012). Measurement of the neutrino velocity with the ICARUS detector at the CNGS beam. *Physics Letters B*, 713(1), 17–22. [doi:10.1016/j.physletb.2012.05.033](https://doi.org/10.1016/j.physletb.2012.05.033)

- † Argyris, C., & Schön, D. A. (1978). *Organizational Learning: A Theory of Action Perspective*. Addison-Wesley.

- † Arrow, K. J., & Fisher, A. C. (1974). Environmental preservation, uncertainty, and irreversibility. *Quarterly Journal of Economics*, 88(2), 312–319. [doi:10.2307/1883074](https://doi.org/10.2307/1883074)

- † Ashby, W. R. (1960). *Design for a Brain* (2nd ed.). Chapman & Hall.

- Augustine (c. 426). *The City of God*, Book XI, chapter 26.

- † Bartley, W. W., III (1962). *The Retreat to Commitment*. Knopf.

- Basic Law for the Federal Republic of Germany, [Article 79(3)](https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html).

- † Bateson, G. (1972). *Steps to an Ecology of Mind*. Chandler.

- Blanchette, D. (2026). *Don’t Break the Loop: An essay about error, wisdom, and the machinery of discovering we are wrong*. Zenodo. [doi:10.5281/zenodo.22047692](https://doi.org/10.5281/zenodo.22047692)

- † Clemen, R. T., & Winkler, R. L. (1985). Limits for the precision and value of information from dependent sources. *Operations Research*, 33(2), 427–442. [doi:10.1287/opre.33.2.427](https://doi.org/10.1287/opre.33.2.427)

- Cromwell, O. (1650). Letter to the General Assembly of the Kirk of Scotland, 3 August.

- † Dennett, D. C. (1995). *Darwin’s Dangerous Idea*. Simon & Schuster.

- Hadfield-Menell, D., Dragan, A., Abbeel, P., & Russell, S. (2017). The off-switch game. *Proceedings of IJCAI 2017*. [arXiv:1611.08219](https://arxiv.org/abs/1611.08219)

- † Heawood, P. J. (1890). Map-colour theorem. *Quarterly Journal of Pure and Applied Mathematics*, 24, 332–338.

- † Hess, C., & Ostrom, E. (Eds.) (2007). *Understanding Knowledge as a Commons*. MIT Press.

- Huang, J., et al. (2024). Large language models cannot self-correct reasoning yet. *ICLR 2024*. [arXiv:2310.01798](https://arxiv.org/abs/2310.01798)

- Ioannidis, J. P. A. (2012). Why science is not necessarily self-correcting. *Perspectives on Psychological Science*, 7(6), 645–654. [doi:10.1177/1745691612464056](https://doi.org/10.1177/1745691612464056)

- Jovanovic, V. (2026). *What Structural Intelligence Is: Intelligence as Answerable Revision Under Constraint*. Zenodo. [doi:10.5281/zenodo.19892778](https://doi.org/10.5281/zenodo.19892778)

- Kadavath, S., et al. (2022). Language models (mostly) know what they know. [arXiv:2207.05221](https://arxiv.org/abs/2207.05221)

- † Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux.

- † Kahneman, D., & Tversky, A. (1973). On the psychology of prediction. *Psychological Review*, 80(4), 237–251. [doi:10.1037/h0034747](https://doi.org/10.1037/h0034747)

- Kalai, A. T., Nachum, O., Vempala, S. S., & Zhang, E. (2025). Why language models hallucinate. [arXiv:2509.04664](https://arxiv.org/abs/2509.04664)

- † Kempe, A. B. (1879). On the geographical problem of the four colours. *American Journal of Mathematics*, 2(3), 193–200. [doi:10.2307/2369235](https://doi.org/10.2307/2369235)

- Kepecs, A., Uchida, N., Zariwala, H. A., & Mainen, Z. F. (2008). Neural correlates, computation and behavioural impact of decision confidence. *Nature*, 455, 227–231. [doi:10.1038/nature07200](https://doi.org/10.1038/nature07200)

- Kim, E., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. *ICML 2025*. [arXiv:2506.07962](https://arxiv.org/abs/2506.07962)

- Klein, L., Kyewski, B., Allen, P. M., & Hogquist, K. A. (2014). Positive and negative selection of the T cell repertoire: what thymocytes see (and don’t see). *Nature Reviews Immunology*, 14(6), 377–391. [doi:10.1038/nri3667](https://doi.org/10.1038/nri3667)

- Kumaran, D., Pătrăucean, V., Osindero, S., Veličković, P., & Daw, N. (2026). How LLMs detect and correct their own errors: The role of internal confidence signals. Preprint. [arXiv:2604.22271](https://arxiv.org/abs/2604.22271)

- Lazer, D., Kennedy, R., King, G., & Vespignani, A. (2014). The parable of Google Flu: Traps in big data analysis. *Science*, 343(6176), 1203–1205. [doi:10.1126/science.1248506](https://doi.org/10.1126/science.1248506)

- Lieber, J., Mailly, J.-G., Marquis, P., Prade, H., & Rollin, F. (2024). Some thoughts about artificial stupidity and artificial dumbness. *AI Communications*, 37(3), 377–391. [doi:10.3233/aic-220322](https://doi.org/10.3233/aic-220322)

- † Lindley, D. V. (1985). *Making Decisions* (2nd ed.). Wiley.

- † Longino, H. E. (1990). *Science as Social Knowledge*. Princeton University Press.

- † Longino, H. E. (2002). *The Fate of Knowledge*. Princeton University Press.

- Lorenz, J., Rauhut, H., Schweitzer, F., & Helbing, D. (2011). How social influence can undermine the wisdom of crowd effect. *PNAS*, 108(22), 9020–9025. [doi:10.1073/pnas.1008636108](https://doi.org/10.1073/pnas.1008636108)

- † Makinson, D. C. (1965). The paradox of the preface. *Analysis*, 25(6), 205–207. [doi:10.1093/analys/25.6.205](https://doi.org/10.1093/analys/25.6.205)

- Marshall, B. J., & Warren, J. R. (1984). Unidentified curved bacilli in the stomach of patients with gastritis and peptic ulceration. *The Lancet*, 323(8390), 1311–1315. [doi:10.1016/S0140-6736(84)91816-6](https://doi.org/10.1016/s0140-6736%2884%2991816-6)

- † Mellers, B., Hertwig, R., & Kahneman, D. (2001). Do frequency representations eliminate conjunction effects? An exercise in adversarial collaboration. *Psychological Science*, 12(4), 269–275. [doi:10.1111/1467-9280.00350](https://doi.org/10.1111/1467-9280.00350)

- Mill, J. S. (1859). *On Liberty*, chapter 2.

- † Müller-Lyer, F. C. (1889). Optische Urteilstäuschungen. *Archiv für Anatomie und Physiologie, Physiologische Abteilung*, Supplement, 263–270.

- † Nelson, T. O., & Narens, L. (1990). Metamemory: A theoretical framework and new findings. *Psychology of Learning and Motivation*, 26, 125–173. [doi:10.1016/S0079-7421(08)60053-5](https://doi.org/10.1016/S0079-7421%2808%2960053-5)

- Onze Taal (1948). [Zich realiseeren](https://dbnl.org/tekst/_taa014194801_01/_taa014194801_01_0178.php).

- OPERA collaboration (2011). Measurement of the neutrino velocity with the OPERA detector in the CNGS beam. First version, September 2011. [arXiv:1109.4897v1](https://arxiv.org/abs/1109.4897v1)

- OPERA collaboration (2012). Measurement of the neutrino velocity with the OPERA detector in the CNGS beam. *Journal of High Energy Physics*, 2012(10), 93. [doi:10.1007/JHEP10(2012)093](https://doi.org/10.1007/JHEP10%282012%29093)

- Open Science Collaboration (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716. [doi:10.1126/science.aac4716](https://doi.org/10.1126/science.aac4716)

- † Ostrom, E. (1990). *Governing the Commons*. Cambridge University Press.

- Peirce, C. S. (1931). *Collected Papers*, vol. 1, paragraph 135. Harvard University Press.

- † Plato. *Apology*.

- † Popper, K. R. (1959). *The Logic of Scientific Discovery*. Hutchinson.

- † Seth, A. (2021). *Being You: A New Science of Consciousness*. Faber & Faber.

- † Simon, H. A. (1955). A behavioral model of rational choice. *Quarterly Journal of Economics*, 69(1), 99–118. [doi:10.2307/1884852](https://doi.org/10.2307/1884852)

- † Srivastava, N., Hinton, G., Krizhevsky, A., Sutskever, I., & Salakhutdinov, R. (2014). Dropout: A simple way to prevent neural networks from overfitting. *Journal of Machine Learning Research*, 15, 1929–1958.

- Trazzi, M., & Yampolskiy, R. V. (2018). Building safer AGI by introducing artificial stupidity. [arXiv:1808.03644](https://arxiv.org/abs/1808.03644)

- van Hoek, A. J. (2026a). *The Room: From Incompatible Certainty to a Constitution for Learning*. [Evolution by Emergence repository](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/main/papers/the-room-learning-constitution).

- van Hoek, A. J. (2026b). *No god in the system*. Revised essay, 25 December. [Evolution by Emergence repository](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/Individual_essays/No-god-in-the-system.md).

- van Hoek, A. J. (2026c). *Evolution by Emergence: A Theory of Persistence, Emergence, Learning, and Correctable Intelligence* (v24.1). Zenodo. [doi:10.5281/zenodo.15207807](https://doi.org/10.5281/zenodo.15207807)

- Wang, J. Z. (2026). MIRROR: A hierarchical benchmark for metacognitive calibration in large language models. Preprint. [arXiv:2604.19809](https://arxiv.org/abs/2604.19809)

- † Watkins, J. W. N. (1969). Comprehensively critical rationalism. *Philosophy*, 44(167), 57–62. [doi:10.1017/s0031819100024062](https://doi.org/10.1017/s0031819100024062)
