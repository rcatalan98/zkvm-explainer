# zkVM Explainer Animation

A ManimGL animation that explains how RISC-V zkVMs (zero-knowledge virtual machines) work. Focused on verifiable computation concepts for developers and crypto-curious audiences.

## What This Project Does

This animation explains zkVMs through a 4-part narrative:

1. **Simplified Flow** - High-level overview: Public Inputs + Program -> zkVM -> Proof -> Verification
2. **Function Abstraction** - Think of it as proving f(x) = y with pk/vk, prove(), verify()
3. **Fibonacci Example** - Concrete example with public inputs a_0, a_1 and result a_k
4. **Detailed Technical Flow** - Full pipeline: Compiler -> VM -> Prover (FRI) -> Verifier

---

## Narrative & Visual Design

### Scene 1: Simplified Flow

**Goal**: Show the high-level zkVM pipeline

**Visuals**:
- Left: "Public Inputs" and "Program" stacked (blue boxes)
- Center: "zkVM" (yellow, larger)
- Right: "Proof" -> "Verification" (green/purple)
- Checkmark on successful verification

---

### Scene 2: Function Abstraction

**Goal**: Conceptualize zkVM as proving f(x) = y

**Visuals**:
- Intro text about proving function correctness
- 5-step process appearing one by one:
  1. Define the function f (Rust Code)
  2. Compile it to an ELF
  3. Generate the proving key (pk) and verifying key (vk)
  4. Generate the proof pi that f(x) = y using prove(pk, x, y)
  5. Verify the proof pi using verify(vk, x, y, pi)

---

### Scene 3: Fibonacci Example

**Goal**: Concrete example with Fibonacci sequence

**Visuals**:
- Public Inputs box with a_0 (first element) and a_1 (second element)
- Yellow computation box with formula: a_{n+2} = a_{n+1} + a_n
- Result box with a_k (k-th element output)
- Arrows showing data flow between boxes

---

### Scene 4: Detailed Technical Flow

**Goal**: Show the full technical pipeline

**Visuals**:
- Top row: Program (Rust) -> Compiler -> Machine code
- Inputs box feeding into VM
- VM (computes trace) connected to Prover section
- Prover box containing:
  - Row 1: Interpolation -> Extension -> LDE
  - Row 2: Polynomial Constraints -> CP -> LDE -> CP -> FRI
- Verifier box with steps:
  - Receive commitments
  - Query
  - Receive elements & auth paths
  - Check with authentication path
  - Compute verification
- Proof length note: O(polylog(n)) where n = elements in trace

---

## Technical Approach

### Color Scheme

| Concept | Color | Use |
|---------|-------|-----|
| Input/Program | BLUE_E | Program boxes, public inputs |
| zkVM/Execution | YELLOW_E | zkVM, VM, prover components |
| Proof/Output | GREEN_E | Proof boxes, FRI, success indicators |
| Verifier | PURPLE_E | Verifier box |
| Neutral | GREY_D | Compiler, machine code |

### File Structure

```
zkvm-explainer/
├── README.md         # This file - project design
├── requirements.txt  # manimgl dependency
├── components.py     # Reusable animation helpers
├── scenes.py         # All scene implementations
└── .gitignore
```

### Key Components (components.py)

- `labeled_box(text, color)` - Rectangle with centered label
- `code_block(lines)` - Styled code display
- `checkmark()` / `cross_mark()` - Status indicators

### Scenes (scenes.py)

- `SimplifiedFlowScene` - Scene 1: High-level pipeline
- `FunctionAbstractionScene` - Scene 2: f(x) = y concept
- `FibonacciExampleScene` - Scene 3: Concrete example
- `DetailedFlowScene` - Scene 4: Technical deep dive
- `FullExplainer` - All scenes combined

---

## Setup & Usage

### Prerequisites

- Python 3.7+
- FFmpeg
- OpenGL support

### Installation

```sh
# Clone the repo
git clone https://github.com/YOUR_USERNAME/zkvm-explainer.git
cd zkvm-explainer

# Install dependencies
pip install -r requirements.txt
```

### Running

**Note**: If you encounter `staticmethod` errors with pip-installed manimgl, use the local manim project:

```sh
# Using local manim (recommended if you have the 3b1b/manim repo):
PYTHONPATH=/path/to/manim python3 -m manimlib scenes.py SimplifiedFlowScene

# Preview individual scenes
PYTHONPATH=/path/to/manim python3 -m manimlib scenes.py SimplifiedFlowScene
PYTHONPATH=/path/to/manim python3 -m manimlib scenes.py FunctionAbstractionScene
PYTHONPATH=/path/to/manim python3 -m manimlib scenes.py FibonacciExampleScene
PYTHONPATH=/path/to/manim python3 -m manimlib scenes.py DetailedFlowScene

# Preview full animation
PYTHONPATH=/path/to/manim python3 -m manimlib scenes.py FullExplainer

# Render to video file
PYTHONPATH=/path/to/manim python3 -m manimlib -w scenes.py FullExplainer
```

### Keyboard Controls (in preview window)

- `d`, `f`, `z` - Interact with scene
- `command + q` or `esc` - Quit

### Useful Flags

- `-w` - Write to file
- `-o` - Write and open
- `-s` - Skip to final frame
- `-n 3` - Skip to animation #3
- `-f` - Fullscreen preview

---

## License

MIT
