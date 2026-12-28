import re

def clean_text(text: str) -> str:
    # remove the page number at the start
    text = re.sub(r"^\d+\n", "", text)
    # remove spaces just before a line break
    text = re.sub(r" +\n", "\n", text)
    # collapse repeated spaces
    text = re.sub(r" +", " ", text)

    text = re.sub(r"\n(?!\d+\.\d+|ARTICLE|[a-z]\)|•)", " ", text)
    
    return text