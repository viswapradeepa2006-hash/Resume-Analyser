import re
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_name(text):
    doc = nlp(text)

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text

    return "Not Found"


def extract_email(text):
    emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)

    if emails:
        return emails[0]

    return "Not Found"


def extract_phone(text):
    phones = re.findall(r'\+?\d[\d\s-]{9,15}', text)

    if phones:
        return phones[0]

    return "Not Found"