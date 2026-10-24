import PyPDF2
import argparse

def extract_text_from_pdf(pdf_path: str) -> str:
    pdf_file = open(pdf_path, 'rb')
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text()

    pdf_file.close()

    return text

def is_pdf(file_path: str) -> bool:
    try:
        PyPDF2.PdfReader(file_path)
        return True
    except Exception:
        return False

def zero_shot_prompt(document1: str, document2: str) -> str:
    prompt = f"""
        You are an expert in analyzing security requirements documents.

        Analyze the two input documents and identify all key data elements what are explicitly mentioned or clearly implied by their security requirements.

        For each identified data element:
        1. Assign a unique dictionary key.
        2. Provide the data element's name.
        3. Identify all relevant security requirements associated with that data element.
        4. Preserve the original meaning of each requirement. Do not introduce requirements that are not supported by the source documents.
        5. Consolidate duplicate or substatantively equivalent requirements assoiciated with the same data element.
        6. Do not infer data elements or requirements beyond what the documents support.
        7. If a requirement applies to multiple data elements, associate it with each relevant element.
        8. Include only key data elements relevant to the security requirements.
        9. Return only a valid Python-style nested dictionary. Do not include explanations, commentary, or Markdown code fences.

        Use the following output structure:

        {{
            "element1": {{
                "name": "Data element name",
                "requirements": [
                    "Requirement 1"
                    "Requirement 2"
                    ...
                ]
            }},
            "element2": {{
                "name": "Another data element name",
                "requirements": [
                    "Requirement 1"
                    "Requirement 2"
                    ...
                ]
            }},
            ...
        }}

        INPUT DOCUMENT 1:
        {document1}

        INPUT DOCUMENT 2:
        {document2}

        Analyze both documents and for each document return the extracted data elements and their associated requirements using the specificied nested dicionary structure.
    """
    return prompt

if __name__ == "__main__":
    #print("In main")
    parser = argparse.ArgumentParser(description='Please add two appropriate PDF file paths')
    parser.add_argument('path1', type=str, help='Path to the first PDF file')
    parser.add_argument('path2', type=str, help='Path to the second PDF file')
    args = parser.parse_args()
    path1 = args.path1
    path2 = args.path2

    print(path1)
    print(path2)

    eval1 = is_pdf(path1)
    eval2 = is_pdf(path2)

    if(eval1 and eval2):
        text1 = extract_text_from_pdf(path1)
        text2 = extract_text_from_pdf(path2)

        print(text1)
        # print(text2)
    else:
        print("One or more of the files are not valid PDFs.")