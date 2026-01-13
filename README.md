# zkVM Explainer Animation

A ManimGL animation that explains how zero-knowledge virtual machines (zkVMs) work. Built for accessibility - focuses on verifiable computation concepts without requiring cryptography background.

## What This Project Does

This animation explains zkVMs through a 4-part narrative:

1. **The Problem** - Why do we need to verify computation?
2. **The Solution** - How zkVMs provide proofs of correct execution
3. **Inside the zkVM** - What happens when code runs through a zkVM
4. **Why It Matters** - Real-world applications

Target audience: Developers, crypto-curious folks, anyone interested in verifiable computation.

---

## Narrative & Visual Design

### Section 1: The Problem (~30 sec)

**Goal**: Establish why verification matters

**Visuals**:
- Server runs a computation (input flows in, output flows out)
- Question appears: "How do we TRUST this result?"
- Two options: "Re-run it yourself" (crossed out - slow/expensive) vs "???"

**Animation flow**:
1. Fade in computation box with input/output arrows
2. Question text appears above
3. "Re-run" option appears, gets X'd out with "slow, expensive" label
4. "???" teases the solution

---

### Section 2: The Solution (~45 sec)

**Goal**: Introduce the zkVM concept

**Visuals**:
- Three-box flow diagram:
  - Left: "Program + Input" (blue)
  - Center: "zkVM" (yellow, larger)
  - Right: "Proof + Output" (green)
- Size comparison showing proof is tiny vs re-running
- Verifier checks proof, checkmark appears

**Animation flow**:
1. Build flow diagram left-to-right with arrows
2. Data flows through the zkVM
3. Small proof emerges on the right
4. Verifier icon appears, checks proof
5. Checkmark + text: "Verify without re-executing"

---

### Section 3: Inside the zkVM (~60 sec)

**Goal**: Demystify what happens inside

**Visuals**:
- Zoomed view of the zkVM box
- Pseudocode block:
  ```
  x = 5
  y = x * 2
  z = y + 3
  return z  // 13
  ```
- Execution trace table showing variable states at each step
- Abstract "Cryptographic Proof Generator" box

**Animation flow**:
1. Zoom into zkVM
2. Pseudocode appears on the left
3. Line-by-line execution:
   - Highlight `x = 5`, trace shows x=5
   - Highlight `y = x * 2`, trace shows y=10
   - Highlight `z = y + 3`, trace shows z=13
   - Highlight `return z`, output shown
4. Trace table transforms/compresses into small "Proof" box
5. Text: "Every step recorded, compressed into proof"

---

### Section 4: Why It Matters (~30 sec)

**Goal**: Concrete applications

**Visuals**:
- Three use case cards appearing:
  - "Scale Blockchains" - verify 1000 transactions with 1 proof
  - "Trustless Cloud" - outsource computation you can verify
  - "Verifiable AI" - prove a model ran correctly

**Animation flow**:
1. Cards fade in one by one
2. Brief pause on each
3. Final tagline: "Prove computation. Trust results."

---

## Technical Approach

### Color Scheme

| Concept | Color | Use |
|---------|-------|-----|
| Input/Program | BLUE_C (#58C4DD) | Program boxes, input data |
| zkVM/Execution | YELLOW_C (#FFFF00) | zkVM box, execution highlights |
| Proof/Output | GREEN_C (#83C167) | Proof boxes, success indicators |
| Verifier | PURPLE_C (#9A72AC) | Verifier icon |
| Backgrounds | Darker variants | BLUE_E, YELLOW_E, etc. |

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
- `flow_diagram(*labels)` - Horizontal boxes with arrows
- `code_block(lines)` - Styled pseudocode display
- `trace_table(headers, rows)` - Execution trace visualization
- `use_case_card(title, description)` - Application cards

### Scenes (scenes.py)

- `ProblemScene` - Section 1
- `SolutionScene` - Section 2
- `InsideScene` - Section 3
- `ApplicationsScene` - Section 4
- `FullExplainer` - All sections combined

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

```sh
# Preview individual scenes (opens interactive window)
manimgl scenes.py ProblemScene
manimgl scenes.py SolutionScene
manimgl scenes.py InsideScene
manimgl scenes.py ApplicationsScene

# Preview full animation
manimgl scenes.py FullExplainer

# Render to video file
manimgl -w scenes.py FullExplainer

# Render and open result
manimgl -o scenes.py FullExplainer
```

### Useful Flags

- `-w` - Write to file
- `-o` - Write and open
- `-s` - Skip to final frame
- `-n 3` - Skip to animation #3
- `-f` - Fullscreen preview

---

## Contributing

Feel free to:
- Adjust timing/pacing
- Improve visual design
- Add more detailed explanations
- Create alternative versions for different audiences

The modular scene structure makes it easy to modify individual sections.

---

## License

MIT
