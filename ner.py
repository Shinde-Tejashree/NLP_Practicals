import spacy
from spacy import displacy
nlp = spacy.load("en_core_web_sm")
sentence = ("Amit met Neha in Pune."
            "Neha visits Amit in Pune."
                      )
sentence_doc = nlp(sentence)
for ent in sentence_doc.ents:
    print(
        f"""
{ent.text = }
{ent.start_char = }
{ent.end_char = }
{ent.label_ = }
spacy.explain('{ent.label_}') = {spacy.explain(ent.label_)}"""
    )
displacy.serve(sentence_doc, style="ent")
