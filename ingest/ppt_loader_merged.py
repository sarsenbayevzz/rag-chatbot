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


def parse_pptx_file_merged(file_path: str, group_size: int = 2):
    file_path = Path(file_path)
    prs = Presentation(str(file_path))
    results = []

    slide_texts = []
    for slide_idx, slide in enumerate(prs.slides, start=1):
        text = extract_text_from_slide(slide)
        if text:
            slide_texts.append((slide_idx, text))

    for i in range(0, len(slide_texts), group_size):
        group = slide_texts[i:i + group_size]
        if not group:
            continue

        start_slide = group[0][0]
        end_slide = group[-1][0]
        merged_text = "\n\n".join([g[1] for g in group])

        first_lines = [line.strip() for line in group[0][1].split("\n") if line.strip()]
        title = first_lines[0] if first_lines else f"Slides {start_slide}-{end_slide}"

        results.append({
            "text": merged_text,
            "source": file_path.name,
            "type": "lecture",
            "chunk_id": f"{file_path.stem}_slides_{start_slide}_{end_slide}",
            "metadata": {
                "title": title,
                "slide_range": [start_slide, end_slide],
                "file_type": file_path.suffix.lower(),
                "chunking_strategy": "merged_2_slides"
            }
        })

    return results