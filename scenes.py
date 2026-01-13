"""
zkVM Explainer Animation Scenes

Run individual scenes:
    manimgl scenes.py ProblemScene
    manimgl scenes.py SolutionScene
    manimgl scenes.py InsideScene
    manimgl scenes.py ApplicationsScene

Run full animation:
    manimgl scenes.py FullExplainer
    manimgl -o scenes.py FullExplainer  # render and open
"""
from manimlib import *
from components import (
    labeled_box, flow_diagram, code_block, trace_table,
    use_case_card, checkmark, cross_mark, computation_box
)


class ProblemScene(Scene):
    """Section 1: The Problem - Why verification matters"""

    def construct(self):
        # Title
        title = Text("The Problem", font_size=48, color=BLUE_C)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Computation box with input/output
        comp_box = computation_box("Computation", color=YELLOW_E)
        comp_box.center()
        comp_box.shift(UP * 0.5)

        self.play(
            FadeIn(comp_box[1]),  # box
            run_time=1
        )
        self.play(
            ShowCreation(comp_box[0]),  # input arrow + label
            ShowCreation(comp_box[2]),  # output arrow + label
            run_time=1
        )
        self.wait(1)

        # Question
        question = Text(
            "How do we TRUST this result?",
            font_size=36,
            t2c={"TRUST": RED}
        )
        question.next_to(comp_box, DOWN, buff=1)

        self.play(Write(question))
        self.wait(1)

        # Option 1: Re-run (bad)
        option1 = Text("Re-run it yourself", font_size=28)
        option1.next_to(question, DOWN, buff=0.8)
        option1.shift(LEFT * 2)

        self.play(FadeIn(option1, shift=UP * 0.3))
        self.wait(0.5)

        # Cross out option 1
        cross = cross_mark(scale=1.2)
        cross.move_to(option1)
        slow_label = Text("(slow, expensive)", font_size=20, color=RED)
        slow_label.next_to(option1, DOWN, buff=0.2)

        self.play(
            FadeIn(cross),
            FadeIn(slow_label),
        )
        self.wait(0.5)

        # Option 2: ???
        option2 = Text("???", font_size=36, color=GREEN_C)
        option2.next_to(question, DOWN, buff=0.8)
        option2.shift(RIGHT * 2)

        self.play(FadeIn(option2, shift=UP * 0.3))
        self.wait(2)

        # Fade out
        self.play(
            FadeOut(VGroup(title, comp_box, question, option1, cross, slow_label, option2))
        )


class SolutionScene(Scene):
    """Section 2: The Solution - zkVM provides verifiable computation"""

    def construct(self):
        # Title
        title = Text("The Solution: zkVM", font_size=48, color=GREEN_C)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Flow diagram: Program+Input -> zkVM -> Proof+Output
        colors = [BLUE_E, YELLOW_E, GREEN_E]
        labels = ["Program\n+ Input", "zkVM", "Proof\n+ Output"]

        # Build manually for more control
        box1 = labeled_box(labels[0], color=colors[0], width=2.2, height=1.2)
        box2 = labeled_box(labels[1], color=colors[1], width=2.5, height=1.5)
        box3 = labeled_box(labels[2], color=colors[2], width=2.2, height=1.2)

        boxes = VGroup(box1, box2, box3)
        boxes.arrange(RIGHT, buff=1.5)
        boxes.center()

        # Arrows
        arrow1 = Arrow(box1.get_right(), box2.get_left(), buff=0.1)
        arrow2 = Arrow(box2.get_right(), box3.get_left(), buff=0.1)

        # Animate flow left to right
        self.play(FadeIn(box1, shift=RIGHT * 0.3))
        self.wait(0.3)
        self.play(ShowCreation(arrow1))
        self.play(FadeIn(box2, shift=RIGHT * 0.3))
        self.wait(0.3)
        self.play(ShowCreation(arrow2))
        self.play(FadeIn(box3, shift=RIGHT * 0.3))
        self.wait(1)

        # Highlight: proof is small
        proof_note = Text("Tiny proof!", font_size=24, color=GREEN_C)
        proof_note.next_to(box3, DOWN, buff=0.3)
        self.play(FadeIn(proof_note))
        self.wait(0.5)

        # Verifier
        verifier = labeled_box("Verifier", color=PURPLE_E, width=1.8, height=1)
        verifier.next_to(box3, DOWN, buff=1.2)

        verify_arrow = Arrow(box3.get_bottom(), verifier.get_top(), buff=0.1)

        self.play(
            ShowCreation(verify_arrow),
            FadeIn(verifier)
        )
        self.wait(0.5)

        # Checkmark
        check = checkmark(scale=1.5)
        check.next_to(verifier, RIGHT, buff=0.3)
        self.play(FadeIn(check, scale=1.5))

        # Key message
        message = Text(
            "Verify without re-executing",
            font_size=32,
            color=GREEN_C
        )
        message.to_edge(DOWN, buff=0.8)
        self.play(Write(message))
        self.wait(2)

        # Fade out
        self.play(
            FadeOut(VGroup(
                title, box1, box2, box3, arrow1, arrow2,
                proof_note, verifier, verify_arrow, check, message
            ))
        )


class InsideScene(Scene):
    """Section 3: Inside the zkVM - Execution, trace, proof"""

    def construct(self):
        # Title
        title = Text("Inside the zkVM", font_size=48, color=YELLOW_C)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Code block (left side)
        code_lines = [
            "x = 5",
            "y = x * 2",
            "z = y + 3",
            "return z",
        ]
        code = code_block(code_lines, font_size=28)
        code.to_edge(LEFT, buff=1)
        code.shift(DOWN * 0.5)

        self.play(FadeIn(code))
        self.wait(0.5)

        # Step label
        step_label = Text("Step 1: Execute", font_size=28, color=YELLOW_C)
        step_label.next_to(code, UP, buff=0.5)
        self.play(Write(step_label))

        # Trace table (right side) - build incrementally
        trace_header = VGroup(
            Text("Step", font_size=20),
            Text("x", font_size=20),
            Text("y", font_size=20),
            Text("z", font_size=20),
        )
        trace_header.arrange(RIGHT, buff=0.8)
        trace_header.to_edge(RIGHT, buff=1.5)
        trace_header.shift(UP * 1.5)

        self.play(FadeIn(trace_header))

        # Get code text lines for highlighting
        code_texts = code[1]  # The text group inside code_block

        # Execute line by line
        trace_rows = []
        row_y_positions = [1.0, 0.5, 0.0, -0.5]

        # Line 1: x = 5
        highlight1 = SurroundingRectangle(code_texts[0], color=YELLOW, buff=0.1)
        self.play(ShowCreation(highlight1))

        row1 = VGroup(
            Text("1", font_size=20),
            Text("5", font_size=20, color=BLUE_C),
            Text("-", font_size=20),
            Text("-", font_size=20),
        )
        row1.arrange(RIGHT, buff=0.8)
        row1.move_to(trace_header.get_center() + DOWN * 0.6)
        self.play(FadeIn(row1))
        trace_rows.append(row1)
        self.wait(0.5)

        # Line 2: y = x * 2
        highlight2 = SurroundingRectangle(code_texts[1], color=YELLOW, buff=0.1)
        self.play(
            ReplacementTransform(highlight1, highlight2)
        )

        row2 = VGroup(
            Text("2", font_size=20),
            Text("5", font_size=20),
            Text("10", font_size=20, color=BLUE_C),
            Text("-", font_size=20),
        )
        row2.arrange(RIGHT, buff=0.8)
        row2.move_to(trace_header.get_center() + DOWN * 1.2)
        self.play(FadeIn(row2))
        trace_rows.append(row2)
        self.wait(0.5)

        # Line 3: z = y + 3
        highlight3 = SurroundingRectangle(code_texts[2], color=YELLOW, buff=0.1)
        self.play(
            ReplacementTransform(highlight2, highlight3)
        )

        row3 = VGroup(
            Text("3", font_size=20),
            Text("5", font_size=20),
            Text("10", font_size=20),
            Text("13", font_size=20, color=BLUE_C),
        )
        row3.arrange(RIGHT, buff=0.8)
        row3.move_to(trace_header.get_center() + DOWN * 1.8)
        self.play(FadeIn(row3))
        trace_rows.append(row3)
        self.wait(0.5)

        # Line 4: return z
        highlight4 = SurroundingRectangle(code_texts[3], color=YELLOW, buff=0.1)
        self.play(
            ReplacementTransform(highlight3, highlight4)
        )

        output_text = Text("Output: 13", font_size=24, color=GREEN_C)
        output_text.next_to(code, DOWN, buff=0.5)
        self.play(FadeIn(output_text))
        self.wait(0.5)
        self.play(FadeOut(highlight4))

        # Step 2: Record trace
        self.play(
            step_label.animate.become(
                Text("Step 2: Record Trace", font_size=28, color=YELLOW_C)
                .move_to(step_label.get_center())
            )
        )

        trace_group = VGroup(trace_header, *trace_rows)
        trace_rect = SurroundingRectangle(trace_group, color=GREEN_C, buff=0.2)
        self.play(ShowCreation(trace_rect))
        self.wait(1)

        # Step 3: Generate proof
        self.play(
            step_label.animate.become(
                Text("Step 3: Generate Proof", font_size=28, color=YELLOW_C)
                .move_to(step_label.get_center())
            )
        )

        # Transform trace into small proof box
        proof_box = labeled_box("Proof", color=GREEN_E, width=1.5, height=0.8, font_size=20)
        proof_box.move_to(trace_group.get_center())

        self.play(
            FadeOut(trace_rect),
            ReplacementTransform(VGroup(trace_header, *trace_rows), proof_box),
            run_time=2
        )
        self.wait(0.5)

        # Final message
        message = Text(
            "Every step recorded, compressed into proof",
            font_size=28,
            color=GREEN_C
        )
        message.to_edge(DOWN, buff=0.8)
        self.play(Write(message))
        self.wait(2)

        # Fade out
        self.play(
            FadeOut(VGroup(title, step_label, code, output_text, proof_box, message))
        )


class ApplicationsScene(Scene):
    """Section 4: Why It Matters - Real-world applications"""

    def construct(self):
        # Title
        title = Text("Why It Matters", font_size=48, color=PURPLE_C)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Use case cards
        card1 = use_case_card(
            "Scale Blockchains",
            "Verify 1000 txs with 1 proof",
            color=BLUE_E
        )
        card2 = use_case_card(
            "Trustless Cloud",
            "Outsource computation safely",
            color=GREEN_E
        )
        card3 = use_case_card(
            "Verifiable AI",
            "Prove model ran correctly",
            color=PURPLE_E
        )

        cards = VGroup(card1, card2, card3)
        cards.arrange(RIGHT, buff=0.5)
        cards.center()

        # Animate cards one by one
        for card in cards:
            self.play(FadeIn(card, shift=UP * 0.3))
            self.wait(0.8)

        self.wait(1)

        # Final tagline
        tagline = Text(
            "Prove computation. Trust results.",
            font_size=36,
            color=WHITE
        )
        tagline.to_edge(DOWN, buff=1)
        self.play(Write(tagline))
        self.wait(2)

        # Fade out
        self.play(
            FadeOut(VGroup(title, cards, tagline))
        )


class FullExplainer(Scene):
    """Complete zkVM explainer - all sections combined"""

    def construct(self):
        # Section 1: The Problem
        self.play_problem_section()

        # Section 2: The Solution
        self.play_solution_section()

        # Section 3: Inside the zkVM
        self.play_inside_section()

        # Section 4: Applications
        self.play_applications_section()

    def play_problem_section(self):
        """Section 1: The Problem"""
        title = Text("The Problem", font_size=48, color=BLUE_C)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        comp_box = computation_box("Computation", color=YELLOW_E)
        comp_box.center()
        comp_box.shift(UP * 0.5)

        self.play(FadeIn(comp_box[1]))
        self.play(
            ShowCreation(comp_box[0]),
            ShowCreation(comp_box[2]),
        )
        self.wait(0.5)

        question = Text(
            "How do we TRUST this result?",
            font_size=36,
            t2c={"TRUST": RED}
        )
        question.next_to(comp_box, DOWN, buff=1)
        self.play(Write(question))
        self.wait(0.5)

        option1 = Text("Re-run it yourself", font_size=28)
        option1.next_to(question, DOWN, buff=0.8)
        option1.shift(LEFT * 2)
        self.play(FadeIn(option1, shift=UP * 0.3))

        cross = cross_mark(scale=1.2)
        cross.move_to(option1)
        slow_label = Text("(slow, expensive)", font_size=20, color=RED)
        slow_label.next_to(option1, DOWN, buff=0.2)
        self.play(FadeIn(cross), FadeIn(slow_label))

        option2 = Text("???", font_size=36, color=GREEN_C)
        option2.next_to(question, DOWN, buff=0.8)
        option2.shift(RIGHT * 2)
        self.play(FadeIn(option2, shift=UP * 0.3))
        self.wait(1)

        self.play(
            FadeOut(VGroup(title, comp_box, question, option1, cross, slow_label, option2))
        )

    def play_solution_section(self):
        """Section 2: The Solution"""
        title = Text("The Solution: zkVM", font_size=48, color=GREEN_C)
        title.to_edge(UP)
        self.play(Write(title))

        colors = [BLUE_E, YELLOW_E, GREEN_E]
        labels = ["Program\n+ Input", "zkVM", "Proof\n+ Output"]

        box1 = labeled_box(labels[0], color=colors[0], width=2.2, height=1.2)
        box2 = labeled_box(labels[1], color=colors[1], width=2.5, height=1.5)
        box3 = labeled_box(labels[2], color=colors[2], width=2.2, height=1.2)

        boxes = VGroup(box1, box2, box3)
        boxes.arrange(RIGHT, buff=1.5)
        boxes.center()

        arrow1 = Arrow(box1.get_right(), box2.get_left(), buff=0.1)
        arrow2 = Arrow(box2.get_right(), box3.get_left(), buff=0.1)

        self.play(FadeIn(box1, shift=RIGHT * 0.3))
        self.play(ShowCreation(arrow1))
        self.play(FadeIn(box2, shift=RIGHT * 0.3))
        self.play(ShowCreation(arrow2))
        self.play(FadeIn(box3, shift=RIGHT * 0.3))

        proof_note = Text("Tiny proof!", font_size=24, color=GREEN_C)
        proof_note.next_to(box3, DOWN, buff=0.3)
        self.play(FadeIn(proof_note))

        verifier = labeled_box("Verifier", color=PURPLE_E, width=1.8, height=1)
        verifier.next_to(box3, DOWN, buff=1.2)
        verify_arrow = Arrow(box3.get_bottom(), verifier.get_top(), buff=0.1)

        self.play(ShowCreation(verify_arrow), FadeIn(verifier))

        check = checkmark(scale=1.5)
        check.next_to(verifier, RIGHT, buff=0.3)
        self.play(FadeIn(check, scale=1.5))

        message = Text("Verify without re-executing", font_size=32, color=GREEN_C)
        message.to_edge(DOWN, buff=0.8)
        self.play(Write(message))
        self.wait(1)

        self.play(
            FadeOut(VGroup(
                title, box1, box2, box3, arrow1, arrow2,
                proof_note, verifier, verify_arrow, check, message
            ))
        )

    def play_inside_section(self):
        """Section 3: Inside the zkVM"""
        title = Text("Inside the zkVM", font_size=48, color=YELLOW_C)
        title.to_edge(UP)
        self.play(Write(title))

        code_lines = ["x = 5", "y = x * 2", "z = y + 3", "return z"]
        code = code_block(code_lines, font_size=28)
        code.to_edge(LEFT, buff=1)
        code.shift(DOWN * 0.5)
        self.play(FadeIn(code))

        step_label = Text("Step 1: Execute", font_size=28, color=YELLOW_C)
        step_label.next_to(code, UP, buff=0.5)
        self.play(Write(step_label))

        trace_header = VGroup(
            Text("Step", font_size=20),
            Text("x", font_size=20),
            Text("y", font_size=20),
            Text("z", font_size=20),
        )
        trace_header.arrange(RIGHT, buff=0.8)
        trace_header.to_edge(RIGHT, buff=1.5)
        trace_header.shift(UP * 1.5)
        self.play(FadeIn(trace_header))

        code_texts = code[1]
        trace_rows = []

        # Line 1
        h1 = SurroundingRectangle(code_texts[0], color=YELLOW, buff=0.1)
        self.play(ShowCreation(h1))
        row1 = VGroup(Text("1", font_size=20), Text("5", font_size=20, color=BLUE_C),
                      Text("-", font_size=20), Text("-", font_size=20))
        row1.arrange(RIGHT, buff=0.8)
        row1.move_to(trace_header.get_center() + DOWN * 0.6)
        self.play(FadeIn(row1))
        trace_rows.append(row1)

        # Line 2
        h2 = SurroundingRectangle(code_texts[1], color=YELLOW, buff=0.1)
        self.play(ReplacementTransform(h1, h2))
        row2 = VGroup(Text("2", font_size=20), Text("5", font_size=20),
                      Text("10", font_size=20, color=BLUE_C), Text("-", font_size=20))
        row2.arrange(RIGHT, buff=0.8)
        row2.move_to(trace_header.get_center() + DOWN * 1.2)
        self.play(FadeIn(row2))
        trace_rows.append(row2)

        # Line 3
        h3 = SurroundingRectangle(code_texts[2], color=YELLOW, buff=0.1)
        self.play(ReplacementTransform(h2, h3))
        row3 = VGroup(Text("3", font_size=20), Text("5", font_size=20),
                      Text("10", font_size=20), Text("13", font_size=20, color=BLUE_C))
        row3.arrange(RIGHT, buff=0.8)
        row3.move_to(trace_header.get_center() + DOWN * 1.8)
        self.play(FadeIn(row3))
        trace_rows.append(row3)

        # Line 4
        h4 = SurroundingRectangle(code_texts[3], color=YELLOW, buff=0.1)
        self.play(ReplacementTransform(h3, h4))
        output_text = Text("Output: 13", font_size=24, color=GREEN_C)
        output_text.next_to(code, DOWN, buff=0.5)
        self.play(FadeIn(output_text))
        self.play(FadeOut(h4))

        # Step 2
        new_label = Text("Step 2: Record Trace", font_size=28, color=YELLOW_C)
        new_label.move_to(step_label.get_center())
        self.play(step_label.animate.become(new_label))

        trace_group = VGroup(trace_header, *trace_rows)
        trace_rect = SurroundingRectangle(trace_group, color=GREEN_C, buff=0.2)
        self.play(ShowCreation(trace_rect))
        self.wait(0.5)

        # Step 3
        new_label2 = Text("Step 3: Generate Proof", font_size=28, color=YELLOW_C)
        new_label2.move_to(step_label.get_center())
        self.play(step_label.animate.become(new_label2))

        proof_box = labeled_box("Proof", color=GREEN_E, width=1.5, height=0.8, font_size=20)
        proof_box.move_to(trace_group.get_center())
        self.play(
            FadeOut(trace_rect),
            ReplacementTransform(VGroup(trace_header, *trace_rows), proof_box),
            run_time=1.5
        )

        message = Text("Every step recorded, compressed into proof", font_size=28, color=GREEN_C)
        message.to_edge(DOWN, buff=0.8)
        self.play(Write(message))
        self.wait(1)

        self.play(FadeOut(VGroup(title, step_label, code, output_text, proof_box, message)))

    def play_applications_section(self):
        """Section 4: Applications"""
        title = Text("Why It Matters", font_size=48, color=PURPLE_C)
        title.to_edge(UP)
        self.play(Write(title))

        card1 = use_case_card("Scale Blockchains", "Verify 1000 txs with 1 proof", color=BLUE_E)
        card2 = use_case_card("Trustless Cloud", "Outsource computation safely", color=GREEN_E)
        card3 = use_case_card("Verifiable AI", "Prove model ran correctly", color=PURPLE_E)

        cards = VGroup(card1, card2, card3)
        cards.arrange(RIGHT, buff=0.5)
        cards.center()

        for card in cards:
            self.play(FadeIn(card, shift=UP * 0.3))
            self.wait(0.5)

        tagline = Text("Prove computation. Trust results.", font_size=36, color=WHITE)
        tagline.to_edge(DOWN, buff=1)
        self.play(Write(tagline))
        self.wait(2)

        self.play(FadeOut(VGroup(title, cards, tagline)))
