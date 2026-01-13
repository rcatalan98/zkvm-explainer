"""
Reusable ManimGL components for zkVM explainer animation.
"""
from manimlib import *


def labeled_box(text, color=BLUE_E, width=2, height=1, font_size=24):
    """Create a rectangle with centered text label."""
    box = Rectangle(width=width, height=height)
    box.set_fill(color, opacity=0.7)
    box.set_stroke(color, width=2)
    label = Text(text, font_size=font_size)
    label.move_to(box.get_center())
    return VGroup(box, label)


def flow_diagram(*labels, colors=None, spacing=1.5, box_width=2, box_height=1):
    """Create a horizontal flow of labeled boxes with arrows."""
    if colors is None:
        colors = [BLUE_E] * len(labels)

    boxes = VGroup(*[
        labeled_box(label, color=colors[i], width=box_width, height=box_height)
        for i, label in enumerate(labels)
    ])
    boxes.arrange(RIGHT, buff=spacing)

    arrows = VGroup(*[
        Arrow(
            boxes[i].get_right(),
            boxes[i + 1].get_left(),
            buff=0.1
        )
        for i in range(len(boxes) - 1)
    ])

    return VGroup(boxes, arrows)


def code_block(lines, font_size=24, line_spacing=0.6):
    """Create a styled code block from a list of code lines."""
    code_texts = VGroup(*[
        Text(line, font="Consolas", font_size=font_size)
        for line in lines
    ])
    code_texts.arrange(DOWN, buff=line_spacing, aligned_edge=LEFT)

    # Add background
    bg = SurroundingRectangle(
        code_texts,
        buff=0.3,
        color=GREY_E,
        fill_color=GREY_E,
        fill_opacity=0.8,
        stroke_width=1
    )

    return VGroup(bg, code_texts)


def trace_table(headers, rows, cell_width=1.2, cell_height=0.5, font_size=20):
    """Create an execution trace table."""
    table_group = VGroup()

    # Header row
    header_cells = VGroup()
    for i, h in enumerate(headers):
        cell = Rectangle(width=cell_width, height=cell_height)
        cell.set_fill(GREY_D, opacity=0.8)
        cell.set_stroke(WHITE, width=1)
        label = Text(h, font_size=font_size, weight=BOLD)
        label.move_to(cell)
        header_cells.add(VGroup(cell, label))
    header_cells.arrange(RIGHT, buff=0)
    table_group.add(header_cells)

    # Data rows
    for row_data in rows:
        row_cells = VGroup()
        for val in row_data:
            cell = Rectangle(width=cell_width, height=cell_height)
            cell.set_fill(GREY_E, opacity=0.6)
            cell.set_stroke(WHITE, width=1)
            label = Text(str(val), font_size=font_size)
            label.move_to(cell)
            row_cells.add(VGroup(cell, label))
        row_cells.arrange(RIGHT, buff=0)
        table_group.add(row_cells)

    table_group.arrange(DOWN, buff=0)
    return table_group


def use_case_card(title, description, color=BLUE_E, width=3.5, height=1.5):
    """Create a use case card with title and description."""
    card = Rectangle(width=width, height=height)
    card.set_fill(color, opacity=0.6)
    card.set_stroke(color, width=2)

    title_text = Text(title, font_size=24, weight=BOLD)
    desc_text = Text(description, font_size=16, color=GREY_A)

    text_group = VGroup(title_text, desc_text)
    text_group.arrange(DOWN, buff=0.2)
    text_group.move_to(card)

    return VGroup(card, text_group)


def checkmark(color=GREEN, scale=1.0):
    """Create a checkmark symbol."""
    check = Text("✓", font_size=48, color=color)
    check.scale(scale)
    return check


def cross_mark(color=RED, scale=1.0):
    """Create an X mark symbol."""
    cross = Text("✗", font_size=48, color=color)
    cross.scale(scale)
    return cross


def computation_box(label="Computation", color=YELLOW_E, width=2.5, height=1.5):
    """Create a computation box with input/output arrows."""
    box = labeled_box(label, color=color, width=width, height=height)

    input_arrow = Arrow(LEFT * 2, LEFT * 0.5, buff=0)
    input_arrow.next_to(box, LEFT, buff=0.1)
    input_label = Text("input", font_size=18)
    input_label.next_to(input_arrow, UP, buff=0.1)

    output_arrow = Arrow(RIGHT * 0.5, RIGHT * 2, buff=0)
    output_arrow.next_to(box, RIGHT, buff=0.1)
    output_label = Text("output", font_size=18)
    output_label.next_to(output_arrow, UP, buff=0.1)

    return VGroup(
        VGroup(input_arrow, input_label),
        box,
        VGroup(output_arrow, output_label)
    )
