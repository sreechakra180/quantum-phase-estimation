# Demo script: Quantum Phase Estimation

Video: [watch the video](https://sreechakra180.github.io/project-videos/quantum-phase-estimation/) (2:45, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Reading a hidden angle | A quantum operation can turn a state by an angle that you cannot see directly. That angle is called the phase. |
| 0:07 | Reading a hidden angle | In chemistry, the energy of a molecule hides in such a phase. So reading it is an important tool. |
| 0:14 | What it can do | These are the main features. Three counting qubits. Inverse Fourier transform. |
| 0:19 | What it can do | Also: 1,024 simulated runs. Checks against the known answer. |
| 0:25 | Architecture | Three qubits do the counting. |
| 0:28 | Architecture | They control the operation with the hidden angle. |
| 0:31 | Architecture | A transform turns the angles into a number, and we measure it. |
| 0:36 | One run, step by step | Here is one run, step by step. Prepare the qubits. Apply the T gate many times. |
| 0:42 | One run, step by step | Then: apply the inverse transform. Measure. |
| 0:46 | Preparing | The counting qubits start in zero and one at the same time. |
| 0:50 | Preparing | The last qubit gets a state that the operation does not change. Only its angle moves. |
| 0:57 | Collecting the angle | The first qubit feels the angle once, the second twice, the third four times. That is like the digits of a binary number. |
| 1:05 | Back to a number | This part is the famous transform, backwards. First the order of the qubits is reversed. |
| 1:11 | Back to a number | Then the angle of the lower qubits is removed, before each qubit is read. I repaired this order. |
| 1:18 | The measurement | The T gate has the phase one eighth. All one thousand and twenty four runs say exactly that. |
| 1:25 | An angle that does not fit | Now something harder. Three qubits can only show eighths, and zero point three is between two of them. |
| 1:32 | An angle that does not fit | The two neighbours get the most hits, and the nearest one wins. The rest is spread. |
| 1:38 | How to see more | Each extra qubit makes the steps half as wide. Ten qubits show steps of about one thousandth. |
| 1:44 | Why not simply measure it? | If you measure a quantum state, you only get zero or one, and the angle is lost. |
| 1:50 | Why not simply measure it? | So the circuit first moves the angle into the counting qubits. There, it becomes a number that survives the measurement. |
| 1:58 | Design choices | Why is it built this way? A gate with a known answer makes the result easy to check. |
| 2:03 | Size and tools | It is built with Python, Qiskit and Qiskit Aer. |
| 2:07 | Size and tools | In total, it has about 50 lines of code in 5 files. There are no automated tests yet. |
| 2:14 | What a reviewer should know | This is a simulator without errors. On a real machine, noise would blur the result. |
| 2:19 | What a reviewer should know | The numbers of qubits and the angle are written in the script. Make them parameters. |
| 2:25 | What a reviewer should know | There is a printed comparison with the expected value, but no automatic test. |
| 2:31 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:35 | Run it yourself | Its status today: completed, correct result. |
| 2:39 | Closing card | Next: more qubits, a noise model, and one real molecule. |

<!-- detailed-video:end -->
