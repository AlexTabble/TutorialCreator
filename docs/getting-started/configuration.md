# Configuration

## Default Options

Individual tutorial configurations live within `configs/` as `yaml` files.

This includes the **default** values of each tutorial's metadata which can be
changed within the gui. For example:

```yaml
header:
    format: pdf 
    title: "Tutorial 1"
    author: ""
    university: "University of the Free State"
    department: "Department of Statistics"
    module_code: "STSM3714"
    module_name: "Inference 2"
    due_date: "22 March 2026"
    total_marks: 50
seed: 42
```

If no changes are made in the gui, and this tutorial is rendered, this will be
the metadata of said tutorial.

# Header Templates

Header template files can be created within `templates/header_templates` and included
in the tutorial's config object. The main one used is:

```markdown
### {{module_code}} - {{title}} - Due: {{due_date}}

- Start working on the tutorials before the tutorial period.
- The tutorial session will be held 14:10-17:00 in Modlec Lab B4. 
- Attend the tutorial from the start i.e. 14:10 (or 16:10 for those with clashes), as the student assistants may leave when the last student leaves. (If you finish the tutorial at home and have no questions to ask, then you can just hand your tutorial in at 14:10 at the tutorial session and then leave.) 
- Hand your completed tutorial in to the student assistant before the end of the tutorial session. 

```

The double brackets are explain in [Writing Template files](../creating-tutorials/create-templates.md). Everything else can
be changed without any rendering problems. For example, if the venue or timeslot
changes, it can be changed without any issues.
