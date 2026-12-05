# Literature check (5 December 2026)

Done by the assistant after the first pilot, through a search tool. Abstracts and excerpts were read; no paper was read in full. The authors and years given for Disco and U-Connect are from the assistant's knowledge; the excerpts named the protocols but not all their authors. This is a first check, not an audit (D47).

## Verdict

The core of the rhythms pilot is known. Two fields have it:

1. **Neighbour discovery in wireless sensor networks.** Battery-powered nodes wake on periodic schedules and must find each other without synchronised clocks. Protocols such as Disco (Dutta and Culler, 2008) and U-Connect (Kandhalu and colleagues, 2010) give nodes prime-numbered periods. By the Chinese remainder theorem, two nodes with coprime periods are guaranteed to be awake in the same slot within a bounded time. Later work generalises from primes to co-prime and odd periods (for example Chen and colleagues, "On heterogeneous neighbor discovery in wireless sensor networks", INFOCOM 2015, arXiv:1411.5415; Mc-Dis, arXiv:1307.3630). Excerpts state the failure case too: two devices that choose the same pair of primes risk never finding each other (arXiv:1605.05614). Our R1 and the joining part of R4 are this result in another setting.

2. **Schedules as an intervention in epidemiology.** Splitting a population by schedule is used on purpose to reduce transmission: alternating quarantine, where two cohorts alternate weekly between activity and lockdown (Meidan and colleagues, Nature Communications 2021, doi:10.1038/s41467-020-20324-8); rotating and alternating school cohorts (Landeros and colleagues, PLOS One 2021; several other modelling studies); and staggered workforce shifts (PLOS One 2012, doi:10.1371/journal.pone.0032203). A New York study of rotating school cohorts named teachers as possible bridges across cohorts (Bershteyn and colleagues, medRxiv 2020). That is our "one off-beat member reconnects" result, seen as a risk rather than a benefit. Related work studies how the rhythm of contacts interacts with a pathogen's latent period (Colman, Spies and Bansal, BMC Infectious Diseases 2018) and epidemics on periodic temporal networks (Sejunti, Taylor and Masuda, arXiv:2406.16787).

## What may still be new, to be checked further

- Reading coprimality of rhythms as a measure of a population's **cohesion**, with a baseline of 1/ζ(2) for random rhythms and ζ(3)/ζ(2) for the chance of ever meeting. The number-theoretic facts are classical; the use as a cohesion baseline for social schedules was not found in this first search.
- **How robust schedule fault lines are when schedules slip.** The sensor literature designs around clock drift; the epidemiology literature designs fault lines deliberately. How quickly an unintended fault line in a social population dissolves as schedules slip was not found in this search. That is what version 2 of the pilot tests.
- The link to Evolution by Emergence: cohesion as a property of relations (edges) rather than of sizes or nodes. That is a reading, not a result.

## Consequence for the repository

The rhythms pilot should not be presented as a discovery. Its first results restate known engineering and known epidemiological practice in a common frame. That frame, and the robustness question, are what is left to test.
