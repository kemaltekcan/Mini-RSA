# AI use declaration
| Question | Your answer |
| --- | --- |
| Did you use AI tools? | Yes |
| Which tools? | Claude (Anthropic) |
| For which tasks? | Explaining concepts (Euclid, modular inverse, repeated squaring, Fermat test, RSA), debugging hints, fill-in-the-blank skeletons for some functions and tests, English corrections in the design document, a draft of the README. |
| Example prompts | "fermat test ne işe yarar"; "public keyi n ve e olarak aç ne demek"; "json okutmayı bilmiyorum" |
| Which parts were produced mainly by AI? | No function was produced mainly by AI. I wrote the code myself, but I received fill-in-the-blank skeletons or step-by-step hints for `mod_pow`, `is_prime_trial`, `fermat_test`, `encode`, `decode`, `tests/test_theory.py` and the JSON reading in `attack.py`. Some sentences in design document sections 2 and 4 and the README draft came from Claude's suggestions. plot_times.py was written by Claude; I ran it, checked the timings against the expected √n growth and understood how it works. The report draft (P3D_report.pdf) was written by Claude from my results; I read it, checked the numbers against my outputs and edited it. |
| How did you check that this output is correct? | Hand calculations on small examples, comparison with `pow()` in tests, pytest (8 passed), `main.py` output (BITS AND BYTES), `attack.py` output (EULER WAS HERE). |

We confirm that every member of our team can explain every part of the submitted code.

Signatures: Kemal Tekcan, 240717037