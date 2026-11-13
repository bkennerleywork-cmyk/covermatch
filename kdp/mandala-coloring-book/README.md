# Mandala Serenity: KDP coloring book

Print-ready Amazon KDP paperback: an adult mandala coloring book with 50 original vector designs.

- `output/interior.pdf`: 108-page manuscript (8.5 × 11 in, no bleed)
- `output/cover.pdf`: wraparound cover (back + spine + front, with bleed)
- `previews/`: PNG previews
- `KDP_LISTING.md`: upload settings, description, keywords, categories

Rebuild with `pip install reportlab && python3 build_book.py`. The title, author and design count are set at the top of `build_book.py`. `mandala.py` is the procedural mandala illustration engine.
