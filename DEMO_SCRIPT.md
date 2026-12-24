# Demo script: Quantum Phase Estimation

Video: [watch the video](https://sreechakra180.github.io/project-videos/quantum-phase-estimation/) (2:51, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Look at it, and it is gone | If you measure a quantum angle directly, you only get zero or one. This simulated circuit turns the angle into a number first. |
| 0:08 | Reading a hidden angle | A quantum operation turns a state, and the angle of that turn stays hidden. That angle is called the phase. |
| 0:15 | Reading a hidden angle | In chemistry, the energy of a molecule hides in such a phase. So reading it is an important tool. |
| 0:22 | What it can do | These are the main features. Three counting qubits. Inverse Fourier transform. |
| 0:28 | What it can do | Also: 1,024 simulated runs. Checks against the known answer. |
| 0:34 | Architecture | Three qubits do the counting. |
| 0:36 | Architecture | They control the operation with the hidden angle. |
| 0:40 | Architecture | A transform turns the angles into a number, and we measure it. |
| 0:44 | One run, step by step | Here is one run, step by step. Prepare the qubits. Apply the T gate many times. |
| 0:51 | One run, step by step | Then: apply the inverse transform. Measure. |
| 0:55 | Preparing | The counting qubits start in zero and one at the same time. |
| 0:59 | Preparing | The last qubit gets a state that the operation does not change. Only its angle moves. |
| 1:05 | Collecting the angle | The first qubit feels the angle once, the second twice, the third four times. That is like the digits of a binary number. |
| 1:14 | Back to a number | This part is the famous transform, backwards. First the order of the qubits is reversed. |
| 1:20 | Back to a number | Then the angle of the lower qubits is removed, before each qubit is read. I repaired this order. |
| 1:27 | The measurement | The T gate has the phase one eighth. All one thousand and twenty four runs say exactly that. |
| 1:33 | An angle that does not fit | Now something harder. Three qubits can only show eighths, and zero point three is between two of them. |
| 1:40 | An angle that does not fit | The two neighbours get the most hits, and the nearest one wins. The rest is spread. |
| 1:45 | How to see more | Each extra qubit makes the steps half as wide. Ten qubits show steps of about one thousandth. |
| 1:52 | Why not simply measure it? | If you measure a quantum state, you only get zero or one, and the angle is lost. |
| 1:57 | Why not simply measure it? | So the circuit first moves the angle into the counting qubits. There, it becomes a number that survives the measurement. |
| 2:04 | Design choices | Why is it built this way? A gate with a known answer makes the result easy to check. |
| 2:10 | Size and tools | It is built with Python, Qiskit and Qiskit Aer. |
| 2:13 | Size and tools | In total, it has about 50 lines of code in 5 files. There are no automated tests yet. |
| 2:20 | What a reviewer should know | This is a simulator without errors. On a real machine, noise would blur the result. |
| 2:26 | What a reviewer should know | The numbers of qubits and the angle are written in the script. Make them parameters. |
| 2:31 | What a reviewer should know | There is a printed comparison with the expected value, but no automatic test. |
| 2:37 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:42 | Run it yourself | Its status today: completed, correct result. |
| 2:45 | Closing card | Next: more qubits, a noise model, and one real molecule. |

<!-- detailed-video:end -->
