from PyPDF2 import PdfReader
from argparse import ArgumentParser
from transformers import pipeline
from transformers.pipelines.text_generation import TextGenerationPipeline
from torch import bfloat16
from sys import exit

def extract_text_from_pdf(pdf_path: str) -> str:
    try:
        pdf_file = open(pdf_path, 'rb')
        pdf_reader = PdfReader(pdf_file)
        text = ""

        for page in pdf_reader.pages:
            text += page.extract_text()

        pdf_file.close()

        return text

    except Exception:
        return None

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

def few_shot_prompt(document1: str, document2: str) -> str:
    prompt = f"""
        You are an expert in analyzing security requirements documents.

        Analyze the two input documents and identify all key data elements what are explicitly mentioned or clearly implied by their security requirements.

        For example, if a document mentions "user authentication" as a key data element, you should identify all security requirements related to user authentication and associate them with that data element (ex: enforcing strong password policies, implementing multi-factor authentication).
        Additionally, ensure that any requirements that apply to multiple data elements are associated with each relevant element. 
        Another example is "data encryption," where you would identify all security requirements related to data encryption and associate them with that data element (ex: utilizing AES encryption, rotating encryption keys).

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

        Analyze both documents and for each document return the extracted data elements and their associated requirements using the specificied nested dictionary structure.
    """
    return prompt

def chain_of_thought_prompt(document1: str, document2: str) -> str:
    prompt = f"""
        You are an expert in analyzing security requirements documents.

        Analyze the two input documents and identify all key data elements what are explicitly mentioned or clearly implied by their security requirements.

        For example, read through the files. If a file mentions "user authentication" log it as a key data element and then identify all security requirements related to user authentication and organize them with that data element as shown in the output format below. (examples of user authentication policies: enforcing strong password policies, implementing multi-factor authentication)
        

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

        Analyze both documents and for each document return the extracted data elements and their associated requirements using the specificied nested dictionary structure.
    """
    return prompt

def gemma_3(prompt: str, pipe: TextGenerationPipeline) -> str:
    messages = [
        [
            {
                "role": "system",
                "content": [{
                    "type": "text",
                    "text": "You are a helpful assitant."
                },]
            },
            {
                "role": "user",
                "content": [{
                    "type": "text",
                    "text": prompt
                },]
            },
        ],
    ]

    output = pipe(messages, max_new_tokens=50)
    return(output[0][0]['generated_text'][-1]['content'])

def main():
    parser = ArgumentParser(description='Please add two appropriate PDF file paths')
    parser.add_argument('path1', type=str, help='Path to the first PDF file')
    parser.add_argument('path2', type=str, help='Path to the second PDF file')
    args = parser.parse_args()
    path1 = args.path1
    path2 = args.path2

    text1 = extract_text_from_pdf(path1)
    text2 = extract_text_from_pdf(path2)

    if text1 is None or text2 is None:
        print("One or more of the files are not valid PDFs.")
        return 0

    zero_shot = zero_shot_prompt(text1, text2)

    pipe = pipeline("text-generation", model = "google/gemma-3-1b-it", device = "cpu", dtype = bfloat16)

    print(gemma_3(zero_shot, pipe))

if __name__ == "__main__":
    exit(main())