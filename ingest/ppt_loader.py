from pathlib import Path
from pptx import Presentation


def extract_text_from_slide(slide) -> str:
    texts = []

    for shape in slide.shapes:
        if hasattr(shape, "text") and shape.text:
            text = shape.text.strip()
            if text:
                texts.append(text)

    return "\n".join(texts).strip()


def detect_ppt_type(filename: str) -> str:
    name = filename.lower()

    if "political regime" in name:
        return "lecture"
    if "political system" in name:
        return "lecture"
    if "introduction to political science" in name:
        return "lecture"
    if "politics as the art of public administration" in name:
        return "lecture"
    if "socio-ethnic" in name:
        return "lecture"

    return "lecture"


def parse_pptx_file(file_path: str):
    file_path = Path(file_path)
    prs = Presentation(str(file_path))
    doc_type = detect_ppt_type(file_path.name)

    results = []

    for slide_idx, slide in enumerate(prs.slides, start=1):
        slide_text = extract_text_from_slide(slide)

        if not slide_text:
            continue

        lines = [line.strip() for line in slide_text.split("\n") if line.strip()]
        slide_title = lines[0] if lines else f"Slide {slide_idx}"

        results.append(
            {
                "text": slide_text,
                "source": file_path.name,
                "type": doc_type,
                "chunk_id": f"{file_path.stem}_slide_{slide_idx}",
                "metadata": {
                    "title": slide_title,
                    "slide_number": slide_idx,
                    "file_type": file_path.suffix.lower()
                }
            }
        )

    return results