# Project Layout

The project is structued as a package from within the `src/` directory. 

```text
.
├── configs                 // Default metadata configs live here
├── generated_tutorials     // Output point for tutorials
├── gui.py                  // Tkinter gui
├── main.py
├── pyproject.toml
├── README.md
├── requirements.txt
├── run_gui.bat
├── run_st.bat
├── src
│   ├── tutorialcreator     // PROJECT
│   │   ├── config          // Binds tutorial and question data
│   │   ├── core            // Core data objects live here
│   │   ├── __init__.py
│   │   ├── logger.py
│   │   ├── renderer        // Orchestrates injection and rendering
│   │   ├── tutorials       // Subject subpackages go here (where you will work)
│   │   └── utils.py        // Path constants
├── st.py
├── templates               // Predefined templates go here
│   ├── header_templates
│   ├── macros
│   ├── memo_templates
│   └── question_templates
└── uv.lock
```


## Where further development will go

The next module will be added in the `tutorials/` directory within `src/`. The
current module structure is:

```text
.
├── __init__.py
├── t1
│   ├── __init__.py
│   └── tutorial1.py
├── t2
│   ├── __init__.py
│   └── tutorial2.py
├── t6
│   ├── __init__.py
│   └── tutorial6.py
├── t7
│   ├── __init__.py
│   └── tutorial7.py
└── t9
    ├── __init__.py
    └── tutorial9.py
```

Each subdirectory like `t1` to `t9` represents a tutorial. All logic of the tutorial
lives within its respective `tutorial*.py` file. The `tutorial` and `config` objects
are imported within `__init__.py`.
