# Object Relationships

```mermaid
erDiagram

    GUI ||--|| TUTORIAL : selects

    TUTORIAL ||--|| CONFIG : has
    TUTORIAL ||--o{ QUESTION : contains

    QUESTION ||--|| LOADER : uses
    LOADER ||--|| SEED_CONTEXT : defines

    TEMPLATE_INJECTOR ||--|| TUTORIAL : injects
    TEMPLATE_INJECTOR ||--|| CONFIG : injects

    QUARTO_RENDERER ||--|| TUTORIAL : renders
    QUARTO_RENDERER ||--|| OUTPUT_FORMAT : uses


    GUI {
        object instance
    }

    TUTORIAL {
        object tutorial_object
    }

    CONFIG {
        object config_object
    }

    QUESTION {
        object question_object
    }

    LOADER {
        object loader_object
    }

    SEED_CONTEXT {
        object seed_context_object
    }

    TEMPLATE_INJECTOR {
        object injector_object
    }

    QUARTO_RENDERER {
        object renderer_object
    }

    OUTPUT_FORMAT {
        enum format_enum
    }

```

## Description

When the user starts the GUI, they select a Tutorial. When selecting a tutorial,
with `importlib` a `Tutorial` and `Config` object is returned. Each tutorial MUST
have a config object which defines the header config paths and seed context. 

Each tutorial contains one or many `Question` objects. The question object defines 
the location of the template of question and its respective memo which each question
must have. Alongside this, each question MUST have a `Loader` object which is 
**lazy loaded**:

```python
q = Question(..., loader = QLoader) //Notice no () at the QLoader()
```

The loader contains all logic pertaining to the calculations of that question.

Upon pressing "Render", the `Tutorial` and `Config` objects are passed to a
`TemplateInjector` object which adds the values to the placeholders of each question's
templates which is *computed* from the question's `Loader` object.

After all templates are rendered, the `Tutorial` object and `Output Format` enum
is passed to a `QuartoRenderer` object which converts the `.qmd` files to two
desired outputs.
