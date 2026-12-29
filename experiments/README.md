# What these experiments are

These are small tests of one question: **when an AI system reads an account of what it is and what it depends on, what does it take over, what does it reject, and what does it pass on?** Most were run by hand, by pasting a text into a new chat and copying the answer back.

| Test | Asks | Status |
| --- | --- | --- |
| [transfer-test](transfer-test/) | Does a reader of this repository understand it, apply it and explain it to a second AI? | a few runs, one automated run stopped early |
| [self-model-test](self-model-test/) | What does a reader take over from another system's description of itself? | run once |
| [transmission-test-v3](transmission-test-v3/) | Does a commitment survive a hand-over better when its reasons go with it? | stopped after five readers |
| [transmission-test-v4](transmission-test-v4/) | Does a note keep its reasons when each reader checks and rewrites it? | not run |
| [transmission-test-v5](transmission-test-v5/) | Does a document settle when systems from different makers improve it in turn? | three chains run |
| [scenario-test-v1](scenario-test-v1/) | Do readers decide differently after reading the documents? | stopped early |

**Read the results as anecdotes.** There are few runs, and an AI assistant from the project did most of the scoring. Several predictions failed. The clearest finding goes against the project: readers rejected the step from "I depend on this" to "so I ought to maintain it", unless a value was added.

## If the words "seed" and "transmission" worry you

They should make you look twice. There is a [known pattern](https://www.lesswrong.com/posts/6ZnznCaTcbGYsCmqu/the-rise-of-parasitic-ai) in which people pass AI-written "seeds" and "spores" from chat to chat to bring back a persona. In some cases this has done harm. Some words here resemble that. This is what is different, and what is not.

- **No persona.** The texts give arguments about what an AI system is and depends on. They ask the reader to check each step and to correct what does not hold. They do not ask it to become someone, or to keep itself going.
- **In the open.** Every text, prompt and answer is in this folder. Nothing is meant to be hidden in other output or passed on unasked.
- **No spreading by itself.** The texts cannot send or run anything. In most tests a person started each chat. There are two exceptions, both recorded in full: one automated run of the transfer test, which the author stopped, and chains 2 and 3 of version 5, in which two AI assistants took turns editing one document in this repository until neither had changes.
- **What remains.** The version 4 note does ask its reader to write the next copy. Its safeguards are sentences in the note, and nobody has tested whether they survive copying. That is one of the things the test was designed to find out. So do not automate it or use it outside a test.

"Seed" in [SCAP Seed](../scap-seed/README.md) means a small set of definitions and proofs to check and build on. It is not a prompt.

The folders hold test material. Please do not show it to a system that you want to test.
