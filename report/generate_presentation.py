from pathlib import Path

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor


PROJECT_ROOT = Path("/Users/diegocordova/Desktop/COGS181/COGS181_Final_Project")
REPORT_DIR = PROJECT_ROOT / "report"
PLOTS_DIR = PROJECT_ROOT / "plots"
OUTPUT_PPTX = REPORT_DIR / "final_project_presentation.pptx"


BG = RGBColor(250, 248, 242)
TITLE = RGBColor(29, 42, 68)
BODY = RGBColor(45, 45, 45)
ACCENT = RGBColor(42, 127, 98)
SECOND = RGBColor(201, 106, 61)


def set_background(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BG


def add_title(slide, title_text, subtitle_text=None):
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.4), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = title_text
    run.font.name = "Aptos Display"
    run.font.size = Pt(24)
    run.font.bold = True
    run.font.color.rgb = TITLE
    p.alignment = PP_ALIGN.LEFT

    if subtitle_text:
        sub_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.1), Inches(12), Inches(0.5))
        tf2 = sub_box.text_frame
        p2 = tf2.paragraphs[0]
        run2 = p2.add_run()
        run2.text = subtitle_text
        run2.font.name = "Aptos"
        run2.font.size = Pt(11)
        run2.font.color.rgb = SECOND


def add_bullets(slide, bullets, left=0.9, top=1.6, width=5.3, height=4.8):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    first = True
    for bullet in bullets:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.text = bullet
        p.level = 0
        p.font.name = "Aptos"
        p.font.size = Pt(18)
        p.font.color.rgb = BODY
        p.space_after = Pt(8)


def add_table(slide):
    rows, cols = 5, 4
    table = slide.shapes.add_table(rows, cols, Inches(0.7), Inches(1.5), Inches(5.8), Inches(3.0)).table
    headers = ["Dataset", "Model", "Test Loss", "Test BPC"]
    data = [
        ["Shakespeare", "RNN", "2.1804", "3.1456"],
        ["Shakespeare", "LSTM", "1.9429", "2.8030"],
        ["Dickens", "RNN", "2.0080", "2.8970"],
        ["Dickens", "LSTM", "1.7034", "2.4575"],
    ]

    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = TITLE
        for paragraph in cell.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.size = Pt(11)

    for r, row in enumerate(data, start=1):
        for c, value in enumerate(row):
            cell = table.cell(r, c)
            cell.text = value
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
            for paragraph in cell.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(11)
                    run.font.color.rgb = BODY


def add_note_box(slide, text, left, top, width, height, fill_color):
    shape = slide.shapes.add_shape(1, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = fill_color
    tf = shape.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.name = "Aptos"
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(255, 255, 255)


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Slide 1
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Character-Level Text Generation on Shakespeare and Dickens Using RNN and LSTM Models", "COGS 181 Final Project | Implemented in PyTorch")
    add_bullets(slide, [
        "Compare vanilla RNN and LSTM on two literary corpora",
        "Study both architecture effects and dataset effects",
        "Evaluate with test loss, bits-per-character, and text samples",
    ], width=8.0, height=3.0)
    add_note_box(slide, "Main claim: LSTM outperforms RNN on both datasets.", 0.9, 4.8, 8.7, 0.8, ACCENT)

    # Slide 2
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Motivation")
    add_bullets(slide, [
        "Character-level modeling makes model failures easy to observe",
        "The model must learn spelling, punctuation, formatting, and sequence structure directly from raw text",
        "Shakespeare and Dickens provide contrasting styles: dramatic dialogue vs narrative prose",
    ], width=11.5, height=4.5)

    # Slide 3
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Research Questions")
    add_bullets(slide, [
        "Does LSTM outperform vanilla RNN under the same training setup?",
        "Does corpus style affect character-level modeling difficulty?",
        "Can quantitative metrics and qualitative samples tell the same story?",
    ], width=11.0, height=4.0)
    add_note_box(slide, "Controlled experiment: same hyperparameters, architecture and dataset are the main variables.", 0.9, 4.8, 11.0, 0.8, SECOND)

    # Slide 4
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Method")
    add_bullets(slide, [
        "Vocabulary built directly from characters appearing in each corpus",
        "One-hot character input; task is next-character prediction",
        "Sequence length = 128, hidden size = 128",
        "Adam optimizer, learning rate = 0.005, 3000 training iterations",
        "80/10/10 split for train, validation, and test",
        "Metrics: test loss, bits-per-character, and generated samples",
    ], width=11.3, height=4.8)

    # Slide 5
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Experimental Setup")
    add_bullets(slide, [
        "Shakespeare + RNN",
        "Shakespeare + LSTM",
        "Dickens + RNN",
        "Dickens + LSTM",
    ], width=5.0, height=3.0)
    add_note_box(slide, "All four runs use the same hyperparameters to keep the comparison fair.", 0.9, 4.4, 8.5, 0.8, ACCENT)

    # Slide 6
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Quantitative Results")
    add_table(slide)
    fig1 = str(PLOTS_DIR / "report_figure_1_performance.png")
    slide.shapes.add_picture(fig1, Inches(6.9), Inches(1.4), width=Inches(5.9))
    add_note_box(slide, "Figure 1: LSTM beats RNN on both datasets; Dickens LSTM is best overall.", 0.8, 5.8, 11.8, 0.7, SECOND)

    # Slide 7
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Learning Dynamics")
    fig2 = str(PLOTS_DIR / "report_figure_2_learning_curves.png")
    slide.shapes.add_picture(fig2, Inches(0.8), Inches(1.3), width=Inches(11.8))
    add_note_box(slide, "Figure 2: LSTM maintains lower validation loss during training on both corpora.", 0.9, 6.2, 11.0, 0.6, ACCENT)

    # Slide 8
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Qualitative Findings")
    add_bullets(slide, [
        "Low temperature (0.5): safer and more readable, but more repetitive",
        "Medium temperature (1.0): best balance between coherence and diversity",
        "High temperature (1.2): more creative, but noisier and less stable",
        "RNN samples often repeated short phrases or collapsed into loops",
        "LSTM samples showed better punctuation, word structure, and style",
    ], width=11.5, height=4.8)

    # Slide 9
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_title(slide, "Conclusion")
    add_bullets(slide, [
        "LSTM outperformed vanilla RNN on both Shakespeare and Dickens",
        "Best overall model: Dickens LSTM",
        "Dickens was easier to model than Shakespeare under both architectures",
        "Future work: larger hidden sizes, GRU baseline, more corpora",
    ], width=11.0, height=4.5)
    add_note_box(slide, "Final takeaway: architecture matters, and corpus style matters too.", 0.9, 5.6, 10.2, 0.7, SECOND)

    prs.save(OUTPUT_PPTX)
    print(OUTPUT_PPTX)


if __name__ == "__main__":
    main()
