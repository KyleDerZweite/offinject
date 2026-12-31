# Accessibility

offinject is a developer-facing Python library and command line tool. It has no graphical interface of its own; its outputs are Office documents generated from caller-provided templates.

We have not run a dedicated accessibility audit of the library, the CLI messages, the documentation, or the generated Excel and PowerPoint files. The accessibility of a produced workbook or presentation depends mainly on the source template and the content the caller writes into it. The library avoids rebuilding the document object model, so it generally preserves existing headings, alt text, reading order and accessibility metadata, but it does not currently add or repair those features.

The command line uses plain text, standard streams and conventional exit codes. It does not require a mouse, color-only cues, audio or a graphical display.

If you encounter an accessibility barrier in the CLI output, the documentation or a generated file, please open an issue or email [info@kylehub.dev](mailto:info@kylehub.dev) with the details and a synthetic reproduction.
