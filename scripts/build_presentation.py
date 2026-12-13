"""Build the project presentation: python scripts/build_presentation.py"""
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

OUT = Path(__file__).resolve().parents[1] / "Generative_AI_Content_Repurposing_Assistant.pptx"
NAVY, BLUE, INK = RGBColor(20, 35, 61), RGBColor(48, 96, 178), RGBColor(48, 58, 75)

slides = [
    ("Generative AI", "Content Repurposing Assistant\nInternship training prototype · Standalone simulated client"),
    ("Problem and goal", "Start with one approved article.\nCreate short posts for multiple channels.\nKeep every claim grounded in the source."),
    ("User journey", "01  Paste approved source\n02  Choose voice, platforms, and length\n03  Generate and inspect drafts\n04  Review uncertainty, then export JSON"),
    ("Small, auditable architecture", "Streamlit interface → source cleaning → local mock or API adapter\n→ output contract validation → drafts and JSON download\n\nNo publishing integration, database, or company connection."),
    ("Safety and output contract", "Source text is untrusted data; instruction-like lines are filtered.\nPosts require platform and text fields and obey a character cap.\nAn uncertainty note accompanies every successful generation.\nHuman review is required; automated checks cannot prove entailment."),
    ("Acceptance examples", "Normal article → one post per selected platform\nShort or blank input → clear error, no output\nInjection-like source line → ignored with warning\nMissing API key → safe error, no fabricated result"),
    ("Limitations and next steps", "Mock mode is templated; API behavior depends on provider and model.\nGrounding checks are heuristic.\nNext: review with varied approved articles and adversarial cases;\nmeasure claim support with human evaluation."),
    ("Demo", "Run: streamlit run app.py\nUse the sample greenhouse article.\nTry an injection line and a short input.\nDownload the resulting JSON."),
]

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
for i, (title, body) in enumerate(slides):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid(); bg.fore_color.rgb = NAVY if i == 0 else RGBColor(249, 250, 252)
    title_box = slide.shapes.add_textbox(Inches(.8), Inches(.7), Inches(11.7), Inches(1.2))
    p = title_box.text_frame.paragraphs[0]; p.text = title; p.font.size = Pt(32 if i else 40); p.font.bold = True; p.font.color.rgb = RGBColor(255,255,255) if i == 0 else BLUE
    body_box = slide.shapes.add_textbox(Inches(.85), Inches(2.1), Inches(11.5), Inches(4.5))
    tf = body_box.text_frame; tf.word_wrap = True
    for j, line in enumerate(body.splitlines()):
        p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
        p.text = line; p.font.size = Pt(23 if i == 0 else 22); p.font.color.rgb = RGBColor(238,243,252) if i == 0 else INK
        p.space_after = Pt(18)
    footer = slide.shapes.add_textbox(Inches(.85), Inches(7.08), Inches(11), Inches(.25))
    fp = footer.text_frame.paragraphs[0]; fp.text = f"CONTENT REPURPOSING ASSISTANT                                       {i+1:02d} / {len(slides):02d}"; fp.font.size = Pt(10); fp.font.color.rgb = RGBColor(184,198,221) if i == 0 else RGBColor(132,145,164)

prs.save(OUT)
print(f"Created {OUT}")
