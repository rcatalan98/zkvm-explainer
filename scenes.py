"""
zkVM Explainer Animation Scenes

Based on the design document, this covers 4 scenes:
1. Simplified Flow: Public Inputs + Program → zkVM → Proof → Verification
2. Function Abstraction: f(x) = y with pk/vk, prove(), verify()
3. Fibonacci Example: a_0, a_1 → computation → a_k
4. Detailed Technical Flow: Compiler → VM → Prover (FRI) → Verifier

Run individual scenes:
    manimgl scenes.py SimplifiedFlowScene
    manimgl scenes.py FunctionAbstractionScene
    manimgl scenes.py FibonacciExampleScene
    manimgl scenes.py DetailedFlowScene

Run full animation:
    manimgl scenes.py FullExplainer
    manimgl -w scenes.py FullExplainer  # render to file
"""
from manimlib import *
from components import labeled_box, code_block, checkmark


class SimplifiedFlowScene(Scene):
    """Scene 1: Simplified flow - Public Inputs + Program → zkVM → Proof → Verification"""

    def construct(self):
        # Title
        title = Text("How RISC-V zkVMs work", font_size=48, color=WHITE)
        subtitle = Text("Simplified flow", font_size=32, color=GREY_A)
        title_group = VGroup(title, subtitle)
        title_group.arrange(DOWN, buff=0.3)
        title_group.to_edge(UP)

        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.2))
        self.wait(0.5)

        # Build flow diagram
        # Left side: Public Inputs and Program stacked
        public_inputs = labeled_box("Public Inputs", color=BLUE_E, width=2.5, height=0.8)
        program = labeled_box("Program", color=BLUE_E, width=2.5, height=0.8)
        left_stack = VGroup(public_inputs, program)
        left_stack.arrange(DOWN, buff=0.3)

        # Center: zkVM (larger)
        zkvm = labeled_box("zkVM", color=YELLOW_E, width=2.5, height=1.8)

        # Right: Proof
        proof = labeled_box("Proof", color=GREEN_E, width=2, height=1)

        # Far right: Verification
        verification = labeled_box("Verification", color=PURPLE_E, width=2.2, height=1)

        # Arrange horizontally
        flow = VGroup(left_stack, zkvm, proof, verification)
        flow.arrange(RIGHT, buff=1.2)
        flow.center()
        flow.shift(DOWN * 0.3)

        # Arrows
        arrow1 = Arrow(left_stack.get_right(), zkvm.get_left(), buff=0.1, color=WHITE)
        arrow2 = Arrow(zkvm.get_right(), proof.get_left(), buff=0.1, color=WHITE)
        arrow3 = Arrow(proof.get_right(), verification.get_left(), buff=0.1, color=WHITE)

        # Animate flow left to right
        self.play(FadeIn(left_stack, shift=RIGHT * 0.3))
        self.wait(0.3)
        self.play(ShowCreation(arrow1))
        self.play(FadeIn(zkvm, shift=RIGHT * 0.3))
        self.wait(0.3)
        self.play(ShowCreation(arrow2))
        self.play(FadeIn(proof, shift=RIGHT * 0.3))
        self.wait(0.3)
        self.play(ShowCreation(arrow3))
        self.play(FadeIn(verification, shift=RIGHT * 0.3))
        self.wait(0.5)

        # Checkmark on verification
        check = checkmark(scale=1.2)
        check.next_to(verification, DOWN, buff=0.3)
        self.play(FadeIn(check, scale=1.5))

        self.wait(2)

        # Fade out
        self.play(FadeOut(VGroup(
            title_group, left_stack, zkvm, proof, verification,
            arrow1, arrow2, arrow3, check
        )))


class FunctionAbstractionScene(Scene):
    """Scene 2: Simplification - f(x) = y with pk/vk, prove, verify"""

    def construct(self):
        # Title
        title = Text("How RISC-V zkVMs work", font_size=48, color=WHITE)
        subtitle = Text("Simplification of the process", font_size=28, color=GREY_A)
        title_group = VGroup(title, subtitle)
        title_group.arrange(DOWN, buff=0.3)
        title_group.to_edge(UP)

        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.2))
        self.wait(0.5)

        # Intro text
        intro = Text(
            "We can think of it as proving the correctness of a function f(x) = y",
            font_size=24,
            color=GREY_A
        )
        intro.next_to(title_group, DOWN, buff=0.5)
        self.play(FadeIn(intro))
        self.wait(1)

        # Steps (displayed one by one)
        steps = [
            ("1.", "Define the function f", "(Rust Code)"),
            ("2.", "Compile it to an ELF", ""),
            ("3.", "Generate the proving key (pk) and verifying key (vk)", ""),
            ("4.", "Generate the proof π that f(x) = y", "using prove(pk, x, y)"),
            ("5.", "Verify the proof π", "using verify(vk, x, y, π)"),
        ]

        step_mobjects = []
        y_start = 1.0

        for i, (num, main_text, sub_text) in enumerate(steps):
            num_mob = Text(num, font_size=28, color=YELLOW_C)
            main_mob = Text(main_text, font_size=26)

            step_line = VGroup(num_mob, main_mob)
            step_line.arrange(RIGHT, buff=0.3)

            if sub_text:
                sub_mob = Text(sub_text, font_size=20, color=GREY_A)
                sub_mob.next_to(main_mob, RIGHT, buff=0.2)
                step_line.add(sub_mob)

            step_line.move_to(ORIGIN)
            step_line.shift(DOWN * (i * 0.7 - 0.5))
            step_line.to_edge(LEFT, buff=1.5)

            step_mobjects.append(step_line)

        # Animate steps one by one
        for step in step_mobjects:
            self.play(FadeIn(step, shift=RIGHT * 0.3))
            self.wait(0.8)

        self.wait(2)

        # Fade out
        all_elements = VGroup(title_group, intro, *step_mobjects)
        self.play(FadeOut(all_elements))


class FibonacciExampleScene(Scene):
    """Scene 3: Fibonacci example with public inputs a_0, a_1 and result a_k"""

    def construct(self):
        # Title
        title = Text("How RISC-V zkVMs work", font_size=48, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.3)

        # Example label
        example_label = Text("Example:", font_size=32, color=YELLOW_C)
        example_label.next_to(title, DOWN, buff=0.4)
        example_label.to_edge(LEFT, buff=1)
        self.play(FadeIn(example_label))

        # Description
        description = Text(
            "Prove that you correctly executed a Fibonacci program\nthat returns a specific value",
            font_size=24
        )
        description.next_to(example_label, DOWN, buff=0.3)
        description.to_edge(LEFT, buff=1)
        self.play(FadeIn(description))
        self.wait(1)

        # Public Inputs box with a_0, a_1
        public_box = Rectangle(width=4, height=2)
        public_box.set_fill(BLUE_E, opacity=0.6)
        public_box.set_stroke(BLUE_C, width=2)

        public_title = Text("Public Inputs", font_size=24, color=WHITE)
        public_title.next_to(public_box, UP, buff=0.1)

        # a_0 and a_1 labels
        a0_label = VGroup(
            Text("a", font_size=28),
            Text("0", font_size=18).shift(DOWN * 0.15 + RIGHT * 0.15)
        )
        a0_label.arrange(RIGHT, buff=0.02)
        a0_desc = Text("First element", font_size=16, color=GREY_A)

        a1_label = VGroup(
            Text("a", font_size=28),
            Text("1", font_size=18).shift(DOWN * 0.15 + RIGHT * 0.15)
        )
        a1_label.arrange(RIGHT, buff=0.02)
        a1_desc = Text("Second element", font_size=16, color=GREY_A)

        a0_group = VGroup(a0_label, a0_desc)
        a0_group.arrange(DOWN, buff=0.15)
        a1_group = VGroup(a1_label, a1_desc)
        a1_group.arrange(DOWN, buff=0.15)

        inputs_content = VGroup(a0_group, a1_group)
        inputs_content.arrange(RIGHT, buff=1)
        inputs_content.move_to(public_box.get_center())

        public_inputs_full = VGroup(public_box, public_title, inputs_content)
        public_inputs_full.shift(LEFT * 3 + DOWN * 0.5)

        self.play(FadeIn(public_inputs_full))
        self.wait(0.5)

        # Computation box (yellow) with formula
        comp_box = Rectangle(width=3.5, height=2)
        comp_box.set_fill(YELLOW_E, opacity=0.6)
        comp_box.set_stroke(YELLOW_C, width=2)

        # Formula: a_{n+2} = a_{n+1} + a_n
        formula = VGroup(
            Text("a", font_size=24),
            Text("n+2", font_size=14).shift(DOWN * 0.12 + RIGHT * 0.1),
            Text(" = ", font_size=24),
            Text("a", font_size=24),
            Text("n+1", font_size=14).shift(DOWN * 0.12 + RIGHT * 0.1),
            Text(" + ", font_size=24),
            Text("a", font_size=24),
            Text("n", font_size=14).shift(DOWN * 0.12 + RIGHT * 0.1),
        )
        formula.arrange(RIGHT, buff=0.05)
        formula.move_to(comp_box.get_center())

        comp_full = VGroup(comp_box, formula)
        comp_full.next_to(public_inputs_full, RIGHT, buff=1.5)

        # Arrow from inputs to computation
        arrow1 = Arrow(
            public_inputs_full.get_right(),
            comp_full.get_left(),
            buff=0.1,
            color=WHITE
        )

        self.play(ShowCreation(arrow1))
        self.play(FadeIn(comp_full))
        self.wait(0.5)

        # Result box with a_k
        result_box = Rectangle(width=2.5, height=1.5)
        result_box.set_fill(GREEN_E, opacity=0.6)
        result_box.set_stroke(GREEN_C, width=2)

        result_title = Text("Result", font_size=20, color=WHITE)
        result_title.next_to(result_box, UP, buff=0.1)

        ak_label = VGroup(
            Text("a", font_size=32),
            Text("k", font_size=20).shift(DOWN * 0.15 + RIGHT * 0.15)
        )
        ak_label.arrange(RIGHT, buff=0.02)
        ak_label.move_to(result_box.get_center())

        result_full = VGroup(result_box, result_title, ak_label)
        result_full.next_to(comp_full, RIGHT, buff=1.5)

        # Arrow from computation to result
        arrow2 = Arrow(
            comp_full.get_right(),
            result_full.get_left(),
            buff=0.1,
            color=WHITE
        )

        self.play(ShowCreation(arrow2))
        self.play(FadeIn(result_full))
        self.wait(2)

        # Fade out
        self.play(FadeOut(VGroup(
            title, example_label, description,
            public_inputs_full, comp_full, result_full,
            arrow1, arrow2
        )))


class DetailedFlowScene(Scene):
    """Scene 4: Detailed technical flow - Compiler, VM, Prover (FRI), Verifier"""

    def construct(self):
        # Title
        title = Text("How RISC-V zkVMs work", font_size=44, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.3)

        # Scale everything down to fit
        scale_factor = 0.85

        # === TOP ROW: Program → Compiler → Machine Code ===
        program = labeled_box("Program\n(Rust code)", color=BLUE_E, width=2, height=1, font_size=18)
        compiler = labeled_box("Compiler", color=GREY_D, width=1.8, height=0.8, font_size=18)
        machine_code = labeled_box("Machine\ncode", color=GREY_D, width=1.8, height=0.8, font_size=18)

        top_row = VGroup(program, compiler, machine_code)
        top_row.arrange(RIGHT, buff=0.8)
        top_row.scale(scale_factor)

        arrow_p_c = Arrow(program.get_right(), compiler.get_left(), buff=0.05, stroke_width=2)
        arrow_c_m = Arrow(compiler.get_right(), machine_code.get_left(), buff=0.05, stroke_width=2)

        top_with_arrows = VGroup(program, arrow_p_c, compiler, arrow_c_m, machine_code)
        top_with_arrows.to_edge(LEFT, buff=0.5)
        top_with_arrows.shift(UP * 1.8)

        # Inputs box
        inputs = labeled_box("Inputs", color=BLUE_E, width=1.5, height=0.7, font_size=18)
        inputs.scale(scale_factor)
        inputs.next_to(machine_code, DOWN, buff=0.5)
        inputs.shift(RIGHT * 0.5)

        self.play(FadeIn(program))
        self.play(ShowCreation(arrow_p_c), FadeIn(compiler))
        self.play(ShowCreation(arrow_c_m), FadeIn(machine_code))
        self.play(FadeIn(inputs))

        # === VM Box ===
        vm = labeled_box("VM\n(Computes trace)", color=YELLOW_E, width=2.2, height=1, font_size=16)
        vm.scale(scale_factor)
        vm.next_to(machine_code, RIGHT, buff=1)
        vm.shift(DOWN * 0.3)

        arrow_m_vm = Arrow(machine_code.get_right(), vm.get_left(), buff=0.05, stroke_width=2)
        arrow_i_vm = Arrow(inputs.get_right(), vm.get_left() + DOWN * 0.2, buff=0.05, stroke_width=2)

        self.play(ShowCreation(arrow_m_vm), ShowCreation(arrow_i_vm), FadeIn(vm))

        # === PROVER SECTION ===
        prover_title = Text("Prover", font_size=20, color=YELLOW_C)

        # Prover pipeline
        interp = labeled_box("Interpolation", color=YELLOW_E, width=1.8, height=0.6, font_size=14)
        ext = labeled_box("Extension", color=YELLOW_E, width=1.5, height=0.6, font_size=14)
        lde = labeled_box("LDE", color=YELLOW_E, width=1.2, height=0.6, font_size=14)

        prover_row1 = VGroup(interp, ext, lde)
        prover_row1.arrange(RIGHT, buff=0.4)

        poly_const = labeled_box("Polynomial\nConstraints", color=YELLOW_E, width=1.8, height=0.7, font_size=12)
        cp = labeled_box("CP", color=YELLOW_E, width=1, height=0.6, font_size=14)
        lde2 = labeled_box("LDE", color=YELLOW_E, width=1, height=0.6, font_size=14)
        cp2 = labeled_box("CP", color=YELLOW_E, width=1, height=0.6, font_size=14)
        fri = labeled_box("FRI", color=GREEN_E, width=1.2, height=0.6, font_size=14)

        prover_row2 = VGroup(poly_const, cp, lde2, cp2, fri)
        prover_row2.arrange(RIGHT, buff=0.3)

        prover_content = VGroup(prover_row1, prover_row2)
        prover_content.arrange(DOWN, buff=0.4)
        prover_content.scale(scale_factor * 0.9)

        # Prover box outline
        prover_box = SurroundingRectangle(prover_content, buff=0.2, color=YELLOW_C, stroke_width=2)
        prover_title.next_to(prover_box, UP, buff=0.1)

        prover_group = VGroup(prover_box, prover_title, prover_content)
        prover_group.next_to(vm, DOWN, buff=0.8)
        prover_group.shift(RIGHT * 1)

        arrow_vm_prover = Arrow(vm.get_bottom(), prover_box.get_top(), buff=0.05, stroke_width=2)

        self.play(ShowCreation(arrow_vm_prover))
        self.play(
            FadeIn(prover_box),
            FadeIn(prover_title),
            FadeIn(prover_content)
        )

        # === VERIFIER SECTION ===
        verifier_title = Text("Verifier", font_size=20, color=PURPLE_C)

        # Verifier steps
        recv_commit = Text("Receive commitments", font_size=12)
        query = Text("Query", font_size=12)
        recv_elem = Text("Receive elements\n& auth. paths", font_size=11)
        check_auth = Text("Check with\nauthentication path", font_size=11)
        compute_ver = Text("Compute\nverification", font_size=11)

        verifier_steps = VGroup(recv_commit, query, recv_elem, check_auth, compute_ver)
        verifier_steps.arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        verifier_steps.scale(scale_factor)

        verifier_box = SurroundingRectangle(verifier_steps, buff=0.2, color=PURPLE_C, stroke_width=2)
        verifier_title.next_to(verifier_box, UP, buff=0.1)

        verifier_group = VGroup(verifier_box, verifier_title, verifier_steps)
        verifier_group.next_to(prover_group, RIGHT, buff=1.5)

        # Arrow from FRI to Verifier
        arrow_fri_ver = Arrow(
            prover_box.get_right(),
            verifier_box.get_left(),
            buff=0.1,
            stroke_width=2
        )

        self.play(ShowCreation(arrow_fri_ver))
        self.play(
            FadeIn(verifier_box),
            FadeIn(verifier_title),
            FadeIn(verifier_steps)
        )

        # Proof length note
        proof_note = VGroup(
            Text("Proof length:", font_size=16),
            Text("O(polylog(n))", font_size=18, color=GREEN_C)
        )
        proof_note.arrange(RIGHT, buff=0.2)
        proof_note.to_edge(DOWN, buff=0.5)

        n_note = Text("n: Elements in the trace", font_size=14, color=GREY_A)
        n_note.next_to(proof_note, DOWN, buff=0.15)

        self.play(FadeIn(proof_note), FadeIn(n_note))

        # Checkmark
        check = checkmark(scale=1.0)
        check.next_to(verifier_box, RIGHT, buff=0.3)
        self.play(FadeIn(check, scale=1.5))

        self.wait(3)

        # Fade out
        self.play(FadeOut(VGroup(
            title,
            program, arrow_p_c, compiler, arrow_c_m, machine_code,
            inputs, arrow_m_vm, arrow_i_vm, vm,
            arrow_vm_prover, prover_group,
            arrow_fri_ver, verifier_group,
            proof_note, n_note, check
        )))


class FullExplainer(Scene):
    """Complete zkVM explainer - all 4 scenes combined"""

    def construct(self):
        # Scene 1: Simplified Flow
        self.play_simplified_flow()

        # Scene 2: Function Abstraction
        self.play_function_abstraction()

        # Scene 3: Fibonacci Example
        self.play_fibonacci_example()

        # Scene 4: Detailed Technical Flow
        self.play_detailed_flow()

    def play_simplified_flow(self):
        """Scene 1"""
        title = Text("How RISC-V zkVMs work", font_size=48, color=WHITE)
        subtitle = Text("Simplified flow", font_size=32, color=GREY_A)
        title_group = VGroup(title, subtitle)
        title_group.arrange(DOWN, buff=0.3)
        title_group.to_edge(UP)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.2))

        public_inputs = labeled_box("Public Inputs", color=BLUE_E, width=2.5, height=0.8)
        program = labeled_box("Program", color=BLUE_E, width=2.5, height=0.8)
        left_stack = VGroup(public_inputs, program)
        left_stack.arrange(DOWN, buff=0.3)

        zkvm = labeled_box("zkVM", color=YELLOW_E, width=2.5, height=1.8)
        proof = labeled_box("Proof", color=GREEN_E, width=2, height=1)
        verification = labeled_box("Verification", color=PURPLE_E, width=2.2, height=1)

        flow = VGroup(left_stack, zkvm, proof, verification)
        flow.arrange(RIGHT, buff=1.2)
        flow.center().shift(DOWN * 0.3)

        arrow1 = Arrow(left_stack.get_right(), zkvm.get_left(), buff=0.1, color=WHITE)
        arrow2 = Arrow(zkvm.get_right(), proof.get_left(), buff=0.1, color=WHITE)
        arrow3 = Arrow(proof.get_right(), verification.get_left(), buff=0.1, color=WHITE)

        self.play(FadeIn(left_stack, shift=RIGHT * 0.3))
        self.play(ShowCreation(arrow1), FadeIn(zkvm, shift=RIGHT * 0.3))
        self.play(ShowCreation(arrow2), FadeIn(proof, shift=RIGHT * 0.3))
        self.play(ShowCreation(arrow3), FadeIn(verification, shift=RIGHT * 0.3))

        check = checkmark(scale=1.2)
        check.next_to(verification, DOWN, buff=0.3)
        self.play(FadeIn(check, scale=1.5))
        self.wait(1.5)

        self.play(FadeOut(VGroup(
            title_group, left_stack, zkvm, proof, verification,
            arrow1, arrow2, arrow3, check
        )))

    def play_function_abstraction(self):
        """Scene 2"""
        title = Text("How RISC-V zkVMs work", font_size=48, color=WHITE)
        subtitle = Text("Simplification of the process", font_size=28, color=GREY_A)
        title_group = VGroup(title, subtitle)
        title_group.arrange(DOWN, buff=0.3)
        title_group.to_edge(UP)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.2))

        intro = Text(
            "We can think of it as proving the correctness of a function f(x) = y",
            font_size=24, color=GREY_A
        )
        intro.next_to(title_group, DOWN, buff=0.5)
        self.play(FadeIn(intro))

        steps = [
            ("1.", "Define the function f", "(Rust Code)"),
            ("2.", "Compile it to an ELF", ""),
            ("3.", "Generate the proving key (pk) and verifying key (vk)", ""),
            ("4.", "Generate the proof π that f(x) = y", "using prove(pk, x, y)"),
            ("5.", "Verify the proof π", "using verify(vk, x, y, π)"),
        ]

        step_mobjects = []
        for i, (num, main_text, sub_text) in enumerate(steps):
            num_mob = Text(num, font_size=28, color=YELLOW_C)
            main_mob = Text(main_text, font_size=26)
            step_line = VGroup(num_mob, main_mob)
            step_line.arrange(RIGHT, buff=0.3)
            if sub_text:
                sub_mob = Text(sub_text, font_size=20, color=GREY_A)
                sub_mob.next_to(main_mob, RIGHT, buff=0.2)
                step_line.add(sub_mob)
            step_line.move_to(ORIGIN).shift(DOWN * (i * 0.7 - 0.5))
            step_line.to_edge(LEFT, buff=1.5)
            step_mobjects.append(step_line)
            self.play(FadeIn(step_line, shift=RIGHT * 0.3))
            self.wait(0.5)

        self.wait(1)
        self.play(FadeOut(VGroup(title_group, intro, *step_mobjects)))

    def play_fibonacci_example(self):
        """Scene 3"""
        title = Text("How RISC-V zkVMs work", font_size=48, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))

        example_label = Text("Example:", font_size=32, color=YELLOW_C)
        example_label.next_to(title, DOWN, buff=0.4).to_edge(LEFT, buff=1)
        self.play(FadeIn(example_label))

        description = Text(
            "Prove that you correctly executed a Fibonacci program\nthat returns a specific value",
            font_size=24
        )
        description.next_to(example_label, DOWN, buff=0.3).to_edge(LEFT, buff=1)
        self.play(FadeIn(description))

        # Public inputs
        public_box = Rectangle(width=4, height=2)
        public_box.set_fill(BLUE_E, opacity=0.6)
        public_box.set_stroke(BLUE_C, width=2)
        public_title = Text("Public Inputs", font_size=24, color=WHITE)
        public_title.next_to(public_box, UP, buff=0.1)

        a0_label = VGroup(Text("a", font_size=28), Text("0", font_size=18).shift(DOWN * 0.15 + RIGHT * 0.15))
        a0_label.arrange(RIGHT, buff=0.02)
        a0_desc = Text("First element", font_size=16, color=GREY_A)
        a0_group = VGroup(a0_label, a0_desc).arrange(DOWN, buff=0.15)

        a1_label = VGroup(Text("a", font_size=28), Text("1", font_size=18).shift(DOWN * 0.15 + RIGHT * 0.15))
        a1_label.arrange(RIGHT, buff=0.02)
        a1_desc = Text("Second element", font_size=16, color=GREY_A)
        a1_group = VGroup(a1_label, a1_desc).arrange(DOWN, buff=0.15)

        inputs_content = VGroup(a0_group, a1_group).arrange(RIGHT, buff=1)
        inputs_content.move_to(public_box.get_center())

        public_inputs_full = VGroup(public_box, public_title, inputs_content)
        public_inputs_full.shift(LEFT * 3 + DOWN * 0.5)
        self.play(FadeIn(public_inputs_full))

        # Computation
        comp_box = Rectangle(width=3.5, height=2)
        comp_box.set_fill(YELLOW_E, opacity=0.6)
        comp_box.set_stroke(YELLOW_C, width=2)
        formula = VGroup(
            Text("a", font_size=24), Text("n+2", font_size=14).shift(DOWN * 0.12 + RIGHT * 0.1),
            Text(" = ", font_size=24),
            Text("a", font_size=24), Text("n+1", font_size=14).shift(DOWN * 0.12 + RIGHT * 0.1),
            Text(" + ", font_size=24),
            Text("a", font_size=24), Text("n", font_size=14).shift(DOWN * 0.12 + RIGHT * 0.1),
        ).arrange(RIGHT, buff=0.05)
        formula.move_to(comp_box.get_center())
        comp_full = VGroup(comp_box, formula)
        comp_full.next_to(public_inputs_full, RIGHT, buff=1.5)

        arrow1 = Arrow(public_inputs_full.get_right(), comp_full.get_left(), buff=0.1, color=WHITE)
        self.play(ShowCreation(arrow1), FadeIn(comp_full))

        # Result
        result_box = Rectangle(width=2.5, height=1.5)
        result_box.set_fill(GREEN_E, opacity=0.6)
        result_box.set_stroke(GREEN_C, width=2)
        result_title = Text("Result", font_size=20, color=WHITE)
        result_title.next_to(result_box, UP, buff=0.1)
        ak_label = VGroup(Text("a", font_size=32), Text("k", font_size=20).shift(DOWN * 0.15 + RIGHT * 0.15))
        ak_label.arrange(RIGHT, buff=0.02).move_to(result_box.get_center())
        result_full = VGroup(result_box, result_title, ak_label)
        result_full.next_to(comp_full, RIGHT, buff=1.5)

        arrow2 = Arrow(comp_full.get_right(), result_full.get_left(), buff=0.1, color=WHITE)
        self.play(ShowCreation(arrow2), FadeIn(result_full))
        self.wait(1.5)

        self.play(FadeOut(VGroup(
            title, example_label, description,
            public_inputs_full, comp_full, result_full, arrow1, arrow2
        )))

    def play_detailed_flow(self):
        """Scene 4"""
        title = Text("How RISC-V zkVMs work", font_size=44, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))

        scale_factor = 0.85

        # Top row
        program = labeled_box("Program\n(Rust code)", color=BLUE_E, width=2, height=1, font_size=18)
        compiler = labeled_box("Compiler", color=GREY_D, width=1.8, height=0.8, font_size=18)
        machine_code = labeled_box("Machine\ncode", color=GREY_D, width=1.8, height=0.8, font_size=18)
        top_row = VGroup(program, compiler, machine_code).arrange(RIGHT, buff=0.8).scale(scale_factor)

        arrow_p_c = Arrow(program.get_right(), compiler.get_left(), buff=0.05, stroke_width=2)
        arrow_c_m = Arrow(compiler.get_right(), machine_code.get_left(), buff=0.05, stroke_width=2)

        top_with_arrows = VGroup(program, arrow_p_c, compiler, arrow_c_m, machine_code)
        top_with_arrows.to_edge(LEFT, buff=0.5).shift(UP * 1.8)

        inputs = labeled_box("Inputs", color=BLUE_E, width=1.5, height=0.7, font_size=18)
        inputs.scale(scale_factor).next_to(machine_code, DOWN, buff=0.5).shift(RIGHT * 0.5)

        self.play(FadeIn(program), ShowCreation(arrow_p_c), FadeIn(compiler))
        self.play(ShowCreation(arrow_c_m), FadeIn(machine_code), FadeIn(inputs))

        # VM
        vm = labeled_box("VM\n(Computes trace)", color=YELLOW_E, width=2.2, height=1, font_size=16)
        vm.scale(scale_factor).next_to(machine_code, RIGHT, buff=1).shift(DOWN * 0.3)

        arrow_m_vm = Arrow(machine_code.get_right(), vm.get_left(), buff=0.05, stroke_width=2)
        arrow_i_vm = Arrow(inputs.get_right(), vm.get_left() + DOWN * 0.2, buff=0.05, stroke_width=2)
        self.play(ShowCreation(arrow_m_vm), ShowCreation(arrow_i_vm), FadeIn(vm))

        # Prover
        prover_title = Text("Prover", font_size=20, color=YELLOW_C)
        interp = labeled_box("Interpolation", color=YELLOW_E, width=1.8, height=0.6, font_size=14)
        ext = labeled_box("Extension", color=YELLOW_E, width=1.5, height=0.6, font_size=14)
        lde = labeled_box("LDE", color=YELLOW_E, width=1.2, height=0.6, font_size=14)
        prover_row1 = VGroup(interp, ext, lde).arrange(RIGHT, buff=0.4)

        poly_const = labeled_box("Polynomial\nConstraints", color=YELLOW_E, width=1.8, height=0.7, font_size=12)
        cp = labeled_box("CP", color=YELLOW_E, width=1, height=0.6, font_size=14)
        lde2 = labeled_box("LDE", color=YELLOW_E, width=1, height=0.6, font_size=14)
        cp2 = labeled_box("CP", color=YELLOW_E, width=1, height=0.6, font_size=14)
        fri = labeled_box("FRI", color=GREEN_E, width=1.2, height=0.6, font_size=14)
        prover_row2 = VGroup(poly_const, cp, lde2, cp2, fri).arrange(RIGHT, buff=0.3)

        prover_content = VGroup(prover_row1, prover_row2).arrange(DOWN, buff=0.4).scale(scale_factor * 0.9)
        prover_box = SurroundingRectangle(prover_content, buff=0.2, color=YELLOW_C, stroke_width=2)
        prover_title.next_to(prover_box, UP, buff=0.1)
        prover_group = VGroup(prover_box, prover_title, prover_content)
        prover_group.next_to(vm, DOWN, buff=0.8).shift(RIGHT * 1)

        arrow_vm_prover = Arrow(vm.get_bottom(), prover_box.get_top(), buff=0.05, stroke_width=2)
        self.play(ShowCreation(arrow_vm_prover), FadeIn(prover_group))

        # Verifier
        verifier_title = Text("Verifier", font_size=20, color=PURPLE_C)
        recv_commit = Text("Receive commitments", font_size=12)
        query = Text("Query", font_size=12)
        recv_elem = Text("Receive elements\n& auth. paths", font_size=11)
        check_auth = Text("Check with\nauthentication path", font_size=11)
        compute_ver = Text("Compute\nverification", font_size=11)

        verifier_steps = VGroup(recv_commit, query, recv_elem, check_auth, compute_ver)
        verifier_steps.arrange(DOWN, buff=0.25, aligned_edge=LEFT).scale(scale_factor)
        verifier_box = SurroundingRectangle(verifier_steps, buff=0.2, color=PURPLE_C, stroke_width=2)
        verifier_title.next_to(verifier_box, UP, buff=0.1)
        verifier_group = VGroup(verifier_box, verifier_title, verifier_steps)
        verifier_group.next_to(prover_group, RIGHT, buff=1.5)

        arrow_fri_ver = Arrow(prover_box.get_right(), verifier_box.get_left(), buff=0.1, stroke_width=2)
        self.play(ShowCreation(arrow_fri_ver), FadeIn(verifier_group))

        # Proof length
        proof_note = VGroup(
            Text("Proof length:", font_size=16),
            Text("O(polylog(n))", font_size=18, color=GREEN_C)
        ).arrange(RIGHT, buff=0.2)
        proof_note.to_edge(DOWN, buff=0.5)
        n_note = Text("n: Elements in the trace", font_size=14, color=GREY_A)
        n_note.next_to(proof_note, DOWN, buff=0.15)
        self.play(FadeIn(proof_note), FadeIn(n_note))

        check = checkmark(scale=1.0)
        check.next_to(verifier_box, RIGHT, buff=0.3)
        self.play(FadeIn(check, scale=1.5))
        self.wait(2)

        self.play(FadeOut(VGroup(
            title, program, arrow_p_c, compiler, arrow_c_m, machine_code,
            inputs, arrow_m_vm, arrow_i_vm, vm,
            arrow_vm_prover, prover_group, arrow_fri_ver, verifier_group,
            proof_note, n_note, check
        )))
