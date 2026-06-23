from enum import Enum

class OutputFormat(Enum):
    """
    Enum class representing the different allowable output formats:

    Supported:
        - HTML (.html)
        - Latex (.tex)
        - Word (.docx)
        - PDF (.pdf)
        
    """
    HTML = 'html'
    LATEX = 'latex'
    WORD = 'docx'
    PDF = 'pdf'
