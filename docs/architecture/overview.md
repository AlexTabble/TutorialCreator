# Overview

Upon executing the software, the `tutorialcreator` package is imported from the
environment as an editable installed package. From within `__init__.py` of the
package, the main API provides functions to:

1. Select tutorials
2. Set Metadata
3. Set Seed
4. Choose Output Format
5. Render selected tutorial

## System Pipeline

The overall execution flow from user input to final product looks like:

```mermaid

flowchart TD
    A[User Entry Point: CLI / GUI / Streamlit] --> B[API Layer: tutorialcreator/__init__.py]
    B --> C[Configuration + Metadata Setup]
    C --> D[Tutorial Selection]
    D --> E[Rendering Pipeline]
    E --> F[Output Files Generated]
```

The whole system can be broken up into four layers:

1. **User Input Layer**
    - Selecting and configuring tutorials
    - Pressing the render button
2. **Core Layer**
    - The `tutorial` and `config` objects are treated as separate entities
3. **Building Layer**
    1. **Injection:** Performs *injection* into templates using data from the `core` layer.
    2. **Rendering**: Uses external dependencies to convert `.qmd` file into desired output
4. **Output Layer**
    - Desired outputs are created in the `generated_tutorials` directory.


## Selecting a Tutorial

```mermaid

flowchart TD
    A[Tutorial Registry Loaded] --> B[User selects Tutorial ID + Subject Code]
    B --> C[Registry resolves module path]
    C --> D[Module imported via importlib]
    D --> E[Tutorial + Config objects returned]
```

The tutorial registry contains the relative paths of all the tutorial `.py` files
which are imported using `importlib`. When a tutorial is created, its relative
path has to be added to the registry to select it via the gui.

## Rendering

```mermaid

flowchart TD
    A[Render Request Triggered] --> B[Tutorial + Config + Output Format passed to Builder]
    B --> C[Template Injector processes content]
    C --> D[Headers + computed fields injected]
    D --> E[.qmd files generated]
    E --> F[Output Renderer exports final formats]
```

---

## Output Results Format


The rendered files are stored within `generated_tutorials/tutorial_name/` after
rendering. For example, If you render Tutorial 1 of the STSM3714 module, the output
folder will look like:

```text
.
├── Tutorial_1.docx
├── Tutorial_1.html
├── Tutorial_1_memo.docx
├── Tutorial_1_memo.html
├── Tutorial_1_memo.pdf
├── Tutorial_1_memo.qmd
├── Tutorial_1.pdf
└── Tutorial_1.qmd
```

The same tutorial has been rendered to multiple output formats as seen here.
