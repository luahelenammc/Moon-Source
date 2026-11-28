# Visual Semantic Projection — synthetic fixture

This example takes one source-linked semantic field and describes three recipient-facing forms: a conversation-compatible text explanation, a static Markdown diagram and a document-ready outline. Each projection carries the same two semantic block IDs and the same textual fallback.

The JSON uses an illustrative `0.1-example` envelope. It is not a finalized schema or API. Every `availability` value is deliberately `unverified` or `not_rendered`; no Chat client, Markdown host, document renderer or interactive runtime was executed. The source is synthetic, write authority is `none`, and every projection says `rendered: false`.

Run the standard-library validator and tests from the repository root:

```sh
python scripts/validate_visual_semantic_projection.py
python scripts/test_visual_semantic_projection.py
```

The validator checks source references, evidence labels, semantic block coverage, accessibility labels, explicit write authority and required fallback when rendering is not verified. It does not prove that the described layouts are visually effective or that any target surface supports them.

Files:

- [Synthetic source note](source.md)
- [Projection fixture](projection.json)
- [Validator](../../scripts/validate_visual_semantic_projection.py)
- [Tests](../../scripts/test_visual_semantic_projection.py)
- [Visual projection guide](../../docs/CONVERSATION_NATIVE_VISUAL_EXPLANATION.md)
