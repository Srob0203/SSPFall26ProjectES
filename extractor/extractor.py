from pathlib import Path
from pypdf import PdfReader
from re import compile, IGNORECASE, sub, fullmatch, split
from json import loads, JSONDecodeError
from transformers import TextGenerationPipeline, pipeline
from transformers.pipelines.pt_utils import KeyDataset
from datasets import Dataset
from yaml import safe_dump
from os import getenv

"""
Task-1: Extractor
"""

"""
Create a function that automatically takes the two documents below as input and applies adequate input validation measures.
Input:  String -> Path of the document that is being parsed.
        String -> Path of the document that is being parsed.
Output: Dictionary -> Mapping of the document and a dictionary mapping each section to a title and a section content.

Takes in 2 document paths and checks that each path points to a correct path with a valid PDF.
It then goes through each page and extracts each section.
"""
def extract_text_from_two_pdfs(document1: str, document2: str) -> dict[str, dict[str, dict[str, str]]]:
    documents = {}
    validated_paths = set()

    for document in [document1, document2]:
        # Document validation
        if not isinstance(document, (str, Path)):
            raise TypeError(f"{document} must be a file path or Path object.")

        file_path = Path(document).expanduser()

        if not file_path.exists():
            raise FileNotFoundError(f"{document} does not exist: {file_path}")

        if not file_path.is_file():
            raise ValueError(f"{document} must be a regular file.")

        if file_path.suffix.lower() != ".pdf":
            raise ValueError(f"{document} must have a PDF extension.")

        if file_path.stat().st_size == 0:
            raise ValueError(f"{document} is empty.")

        resolved_path = file_path.resolve()

        if resolved_path in validated_paths:
            raise ValueError("The two input documents must be different files.")

        validated_paths.add(resolved_path)

        try:
            with open(file_path, "rb") as pdf_file:
                header = pdf_file.read(1024)

                if b"%PDF-" not in header:
                    raise ValueError(f"{document} is not a valid PDF file.")

                pdf_file.seek(0)
                reader = PdfReader(pdf_file)

                if reader.is_encrypted:
                    raise ValueError(f"{document} is password-protected.")

                if len(reader.pages) == 0:
                    raise ValueError(f"{document} contains no pages.")

                # Section extraction
                sections = {}
                current_content = []
                possible_lines = []
                current_section = None
                current_title = None
                start = False
                check_next_page = False
                finished = False
                no_text = True
                heading_pattern = compile(r"^(\d+(?:\.\d+){0,4})\s+([A-Z].+)$")
                status_pattern = compile(r"\((automated|manual)\)", IGNORECASE)

                for page in reader.pages:
                    page_text = page.extract_text() or ""

                    if page_text == "":
                        continue

                    no_text = False
                    lines = page_text.splitlines()
                    lines[:0] = possible_lines

                    for i, line in enumerate(lines):
                        line = line.strip()

                        if not start:
                            if line == "Recommendations":
                                start = True
                            continue

                        if line == "Appendix: Summary Table":
                            finished = True
                            break

                        if not line or fullmatch(r"Page\s+\d{1,3}", line, IGNORECASE) or fullmatch(r"Internal Only\s*-\s*General", line, IGNORECASE):
                            continue

                        match = heading_pattern.match(line)

                        if match:
                            possible_lines = [next_line.strip() for next_line in lines[i:i+3]]
                            has_status = any(status_pattern.search(possible_line) for possible_line in possible_lines)

                            if not has_status:
                                if len(possible_lines) < 3:
                                    check_next_page = True
                                    break

                                possible_lines = []

                                if current_section is not None:
                                    current_content.append(line)
                                continue

                            possible_lines = []

                            if current_section is not None:
                                next_section = match.group(1)
                                current_parts = list(map(int, current_section.split(".")))
                                next_parts = list(map(int, next_section.split(".")))
                                next_section_is_valid = False
                            
                                if len(next_parts) == len(current_parts) + 1 and next_parts[:-1] == current_parts and next_parts[-1] == 1:
                                    next_section_is_valid = True
                            
                                for j in range(min(len(current_parts), len(next_parts))):
                                    if next_parts[j] > current_parts[j]:
                                        if next_parts[:j] == current_parts[:j] and all(part == 1 for part in next_parts[j+1:]):
                                            next_section_is_valid = True

                                if not next_section_is_valid:
                                    current_content.append(line)
                                    continue
                
                            if current_section is not None:
                                sections[current_section] = {
                                    "title": current_title,
                                    "content": "\n".join(current_content).strip()
                                }
                
                            current_section = match.group(1)
                            current_title = match.group(2)
                            current_content = []

                        elif current_section is not None:
                            current_content.append(line)
                    
                    if check_next_page:
                        check_next_page = False
                        continue

                    if finished:
                        break

                if no_text:
                    raise ValueError(f"{document} contains no extractable text. OCR may be required.")
                
                if current_section is not None:
                    sections[current_section] = {
                        "title": current_title,
                        "content": "\n".join(current_content).strip()
                    }

            documents[file_path.name] = sections

        except ValueError:
            raise

        except Exception as error:
            raise RuntimeError(f"Failed to process {document}: {error}") from error

    return documents

"""
Create a function that constructs a zero shot prompt to identify key data elements in the two input documents. Output of this function will be a string.
Input:  String -> Section that will be placed inside the zero shot prompt.
Output: String -> Zero shot prompt with the section included.

Takes in a section as a string and outputs the prompt for the model.
"""
def zero_shot_prompt(zero_section: str) -> str:
    zero_prompt = f"""
        You are an expert in extracting and structuring key data elements (KDEs) from security benchmark documents.
        Your task is to analyze the INPUT SECTION and identify the key data elements that are explicitly mentioned or clearly implied by its security requirements.

        1. Identifying key data elements
            A key data element is a specific resource, configuration item, security attribute, or system component that is directly relevant to one or more security requirements.
            Examples include:
            * Docker daemon configuration
            * Docker socket file
            * Container capabilities
            * Container network configuration
            * Container root filesystem
            * File ownership and permissions
            * Logging configuration
            Identify the actual data element being controlled, configured, protected, or monitored.
            Do not automatically treat a recommendation heading, general security concept, command, or procedure as a key data element.
            Do not create multiple KDEs for the same underlying data element unless the requirements address meaningfully different data elements or attributes.

        2. Extracting security requirements
            For each identified data element:
            * Assign a unique dictionary key, such as "element1".
            * Provide a concise and specific name for the data element.
            * Extract all security requirements associated with that data element.
            * Preserve the original meaning and intent of each requirement.
            * Retain important details, including configuration values, file paths, permissions, ownership, settings, and restrictions when specified.
            * Do not introduce requirements, values, or technical details that are not supported by the input.
            * If a requirement applies to multiple data elements, associate it with each relevant data element.

        3. Distinguishing requirements from procedures
            Distinguish between the security objective and the instructions used to assess or implement it.
            * Security requirements describe the expected secure state, configuration, or behavior of a data element.
            * Audit procedures describe how to verify whether a requirement is satisfied.
            * Remediation procedures describe how to correct a non-compliant configuration.
            * Explanatory information provides context, rationale, impact, or background.
            Extract security requirements, not merely audit commands, verification steps, remediation commands, or explanatory text.
            Do not convert an audit or remediation procedure into a security requirement unless the intended security state is explicitly supported by the input.

        4. Consolidating requirements and KDEs
            * Consolidate duplicate or substantively equivalent requirements associated with the same data element.
            * Preserve requirements that express different security constraints, even if they concern the same data element.
            * Do not merge requirements merely because they share similar wording or terminology.
            * Do not merge distinct data elements simply because they are related.
            * Avoid repeating the same requirement under multiple dictionary keys unless it genuinely applies to multiple data elements.
            For example, file ownership and file permissions are distinct security attributes. Do not combine them into one requirement unless the source explicitly treats them as a single requirement.

        5. Handling ambiguous or irrelevant content
            * Include only data elements that are relevant to the security requirements in the input.
            * Do not include general recommendations that are unrelated to the section's security objective.
            * Do not infer additional security controls from general security best practices.
            * If the input contains no clearly identifiable data elements with associated security requirements, return an empty JSON object.
            * Do not invent missing information to make the output appear complete.

        6. Output format
            Return ONLY a valid JSON object using the following exact structure:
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
            Output requirements:
            * Use sequential dictionary keys: "element1", "element2", and so on.
            * Every element must contain exactly two fields: "name" and "requirements".
            * "name" must be a string.
            * "requirements" must be a list of strings.
            * Every data element has a meaningful, descriptive name.
            * Every requirement is a meaningful security requirement supported by the input section.
            * No hashes, random identifiers, encoded strings, or unexplained sequences of characters are returned.
            * Do not return empty data elements.
            * Do not add metadata, explanations, comments, or additional fields.
            * Do not use Markdown code fences.
            * Ensure the output is syntactically valid JSON.
            * If no relevant data elements are identified, return {{}}.
            
        INPUT SECTION:
        {zero_section}
    """
    
    return zero_prompt

"""
Create a function that constructs a few shot prompt to identify key data elements in the two input documents. Output of this function will be a string.
Input:  String -> Section that will be placed inside the few shot prompt.
Output: String -> Few shot prompt with the section included.

Takes in a section as a string and outputs the prompt for the model.
"""
def few_shot_prompt(few_section: str) -> str:
    few_prompt = f"""
        You are an expert in extracting and structuring key data elements (KDEs) from security benchmark documents.
        Your task is to analyze the INPUT SECTION and identify the key data elements that are explicitly mentioned or clearly implied by its security requirements.

        1. Identifying key data elements
            A key data element is a specific resource, configuration item, security attribute, or system component that is directly relevant to one or more security requirements.
            Examples include:
            * Docker daemon configuration
            * Docker socket file
            * Container capabilities
            * Container network configuration
            * Container root filesystem
            * File ownership and permissions
            * Logging configuration
            Identify the actual data element being controlled, configured, protected, or monitored.
            Do not automatically treat a recommendation heading, general security concept, command, or procedure as a key data element.
            Do not create multiple KDEs for the same underlying data element unless the requirements address meaningfully different data elements or attributes.

        2. Extracting security requirements
            For each identified data element:
            * Assign a unique dictionary key, such as "element1".
            * Provide a concise and specific name for the data element.
            * Extract all security requirements associated with that data element.
            * Preserve the original meaning and intent of each requirement.
            * Retain important details, including configuration values, file paths, permissions, ownership, settings, and restrictions when specified.
            * Do not introduce requirements, values, or technical details that are not supported by the input.
            * If a requirement applies to multiple data elements, associate it with each relevant data element.

        3. Distinguishing requirements from procedures
            Distinguish between the security objective and the instructions used to assess or implement it.
            * Security requirements describe the expected secure state, configuration, or behavior of a data element.
            * Audit procedures describe how to verify whether a requirement is satisfied.
            * Remediation procedures describe how to correct a non-compliant configuration.
            * Explanatory information provides context, rationale, impact, or background.
            Extract security requirements, not merely audit commands, verification steps, remediation commands, or explanatory text.
            Do not convert an audit or remediation procedure into a security requirement unless the intended security state is explicitly supported by the input.

        4. Consolidating requirements and KDEs
            * Consolidate duplicate or substantively equivalent requirements associated with the same data element.
            * Preserve requirements that express different security constraints, even if they concern the same data element.
            * Do not merge requirements merely because they share similar wording or terminology.
            * Do not merge distinct data elements simply because they are related.
            * Avoid repeating the same requirement under multiple dictionary keys unless it genuinely applies to multiple data elements.
            For example, file ownership and file permissions are distinct security attributes. Do not combine them into one requirement unless the source explicitly treats them as a single requirement.

        5. Handling ambiguous or irrelevant content
            * Include only data elements that are relevant to the security requirements in the input.
            * Do not include general recommendations that are unrelated to the section's security objective.
            * Do not infer additional security controls from general security best practices.
            * If the input contains no clearly identifiable data elements with associated security requirements, return an empty JSON object.
            * Do not invent missing information to make the output appear complete.

        6. Output format
            Return ONLY a valid JSON object using the following exact structure:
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
            Output requirements:
            * Use sequential dictionary keys: "element1", "element2", and so on.
            * Every element must contain exactly two fields: "name" and "requirements".
            * "name" must be a string.
            * "requirements" must be a list of strings.
            * Every data element has a meaningful, descriptive name.
            * Every requirement is a meaningful security requirement supported by the input section.
            * No hashes, random identifiers, encoded strings, or unexplained sequences of characters are returned.
            * Do not return empty data elements.
            * Do not add metadata, explanations, comments, or additional fields.
            * Do not use Markdown code fences.
            * Ensure the output is syntactically valid JSON.
            * If no relevant data elements are identified, return {{}}.

        7. Few-shot examples
            Use the following examples to understand how to identify KDEs, extract their requirements, and format the output.

            EXAMPLE 1
            Input section:
            "Ensure that the Docker socket file is owned by root and has permissions set to 660."
            Expected output:
            {{
                "element1": {{
                    "name": "Docker socket file",
                    "requirements": [
                        "The Docker socket file must be owned by root.",
                        "The Docker socket file must have permissions set to 660."
                    ]
                }}
            }}

            EXAMPLE 2
            Input section:
            "Ensure that the Docker daemon logging level is set to info. The Docker daemon configuration file must be owned by root. The permissions on the configuration file must be set to 644."
            Expected output:
            {{
                "element1": {{
                    "name": "Docker daemon logging level",
                    "requirements": [
                        "The Docker daemon logging level must be set to info."
                    ]
                }},
                "element2": {{
                    "name": "Docker daemon configuration file",
                    "requirements": [
                        "The Docker daemon configuration file must be owned by root.",
                        "The Docker daemon configuration file must have permissions set to 644."
                    ]
                }}
            }}

            EXAMPLE 3
            Input section:
            "Ensure that inter-container communication is restricted. To verify this setting, run the command: docker network inspect bridge. If inter-container communication is enabled, disable it in the Docker daemon configuration."
            Expected output:
            {{
                "element1": {{
                    "name": "Inter-container communication configuration",
                    "requirements": [
                        "Inter-container communication must be restricted."
                    ]
                }}
            }}

            EXAMPLE 4
            Input section:
            "Ensure that containers are configured to use a read-only root filesystem. Verify this by inspecting the container configuration. If the root filesystem is writable, recreate the container with the read-only option enabled."
            Expected output:
            {{
                "element1": {{
                    "name": "Container root filesystem",
                    "requirements": [
                        "Containers must be configured to use a read-only root filesystem."
                    ]
                }}
            }}

            EXAMPLE 5
            Input section:
            "The Docker daemon should be configured securely. Implement appropriate security measures and follow organizational security policies."
            Expected output:
            {{}}

        Follow the extraction and formatting patterns demonstrated above. These examples illustrate the expected approach; do not copy their KDEs or requirements into the actual output unless they are supported by the actual INPUT SECTION.
        
        INPUT SECTION:
        {few_section}
    """
    
    return few_prompt

"""
Create a function that constructs a chain of thought prompt to identify key data elements in the two input documents. Output of this function will be a string.
Input:  String -> Section that will be placed inside the chain of thought prompt.
Output: String -> Chain of thought prompt with the section included.

Takes in a section as a string and outputs the prompt for the model.
"""
def chain_of_thought_prompt(COT_section: str) -> str:
    COT_prompt = f"""
        You are an expert in extracting and structuring key data elements (KDEs) from security benchmark documents.
        Your task is to analyze the INPUT SECTION and identify the key data elements that are explicitly mentioned or clearly implied by its security requirements.
        You must use chain-of-thought reasoning to carefully examine the input, evaluate possible interpretations, and make informed decisions before producing the final output.
        Think through the problem step by step. Carefully consider what each statement means, what data element it applies to, and whether it represents an actual security requirement.
        Do not rush to the final answer. Examine the relationships between the security objectives, data elements, and requirements before generating the JSON output.


        1. Identifying key data elements
            A key data element is a specific resource, configuration item, security attribute, or system component that is directly relevant to one or more security requirements.
            Examples include:
            * Docker daemon configuration
            * Docker socket file
            * Container capabilities
            * Container network configuration
            * Container root filesystem
            * File ownership and permissions
            * Logging configuration
            When identifying KDEs, reason carefully about what the security requirement actually controls, configures, protects, or monitors.
            Consider the following questions during your analysis:
            * What specific resource or configuration is the security requirement concerned with?
            * Is the identified item an actual data element, or is it simply a security concept, recommendation, command, or procedure?
            * Are multiple statements referring to the same underlying data element?
            * Are there distinct data elements that should be represented separately?
            Do not automatically treat a recommendation heading, general security concept, command, or procedure as a key data element.
            Do not create multiple KDEs for the same underlying data element unless the requirements address meaningfully different data elements or attributes.

        2. Extracting security requirements
            For each identified data element:
            * Assign a unique dictionary key, such as "element1".
            * Provide a concise and specific name for the data element.
            * Extract all security requirements associated with that data element.
            * Preserve the original meaning and intent of each requirement.
            * Retain important details, including configuration values, file paths, permissions, ownership, settings, and restrictions when specified.
            * Do not introduce requirements, values, or technical details that are not supported by the input.
            * If a requirement applies to multiple data elements, associate it with each relevant data element.
            Think carefully about the relationship between each requirement and itscorresponding KDE.
            Do not simply associate a requirement with a data element because they share similar terminology. Determine whether the requirement actually describes a security constraint on that element.

        3. Distinguishing requirements from procedures
            An important part of this task is distinguishing between the security objective and the instructions used to assess or implement it.
            Consider the meaning and purpose of each statement before deciding whether it should be extracted.
            * Security requirements describe the expected secure state, configuration, or behavior of a data element.
            * Audit procedures describe how to verify whether a requirement is satisfied.
            * Remediation procedures describe how to correct a non-compliant configuration.
            * Explanatory information provides context, rationale, impact, or background.
            Extract security requirements, not merely audit commands, verification steps, remediation commands, or explanatory text.
            Do not convert an audit or remediation procedure into a security requirement unless the intended security state is explicitly supported by the input.
            For example, consider the following statement:
            "Audit: Execute the command stat -c %U:%G /usr/lib/systemd/system/docker.service | grep -v root:root to verify that the file is owned and group owned by root."
            This describes an audit procedure. The command is simply a verification mechanism and must not be extracted as a separate security requirement.
            Similarly, consider:
            "Remediation: Execute chown root:root /usr/lib/systemd/system/docker.service to set the ownership and group ownership of the file to root."
            This describes a remediation procedure. Do not independently convert this instruction into a security requirement unless the intended secure state is explicitly supported by the input.
            Carefully distinguish the actual security objective from the procedures used to achieve or verify it.

        4. Consolidating requirements and KDEs
            After identifying the KDEs and extracting their requirements, carefully review your results for duplication and incorrect associations.
            * Consolidate duplicate or substantively equivalent requirements associated with the same data element.
            * Preserve requirements that express different security constraints, even if they concern the same data element.
            * Do not merge requirements merely because they share similar wording or terminology.
            * Do not merge distinct data elements simply because they are related.
            * Avoid repeating the same requirement under multiple dictionary keys unless it genuinely applies to multiple data elements.
            For example, file ownership and file permissions are distinct security attributes. Do not combine them into one requirement unless the source explicitly treats them as a single requirement.
            Think carefully about whether two requirements describe the same security constraint or represent separate controls that must be preserved.

        5. Handling ambiguous or irrelevant content
            Use careful judgment when interpreting ambiguous statements.
            * Include only data elements that are relevant to the security requirements in the input.
            * Do not include general recommendations that are unrelated to the section's security objective.
            * Do not infer additional security controls from general security best practices.
            * If the input contains no clearly identifiable data elements with associated security requirements, return an empty JSON object.
            * Do not invent missing information to make the output appear complete.
            When a statement is ambiguous, evaluate whether the input provides sufficient evidence to identify a KDE and an associated security requirement.
            Prefer excluding unsupported information over making assumptions.

        6. Output format
            After completing your analysis, return ONLY a valid JSON object using the following exact structure:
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
            Output requirements:
            * Use sequential dictionary keys: "element1", "element2", and so on.
            * Every element must contain exactly two fields: "name" and "requirements".
            * "name" must be a string.
            * "requirements" must be a list of strings.
            * Every data element has a meaningful, descriptive name.
            * Every requirement is a meaningful security requirement supported by the input section.
            * No hashes, random identifiers, encoded strings, or unexplained sequences of characters are returned.
            * Do not return empty data elements.
            * Do not add metadata, explanations, comments, or additional fields.
            * Do not use Markdown code fences.
            * Ensure the output is syntactically valid JSON.
            * If no relevant data elements are identified, return {{}}.

        7. Few-shot examples
            Use the following examples to understand how to identify KDEs, extract their requirements, and format the output.

            EXAMPLE 1
            Input section:
            "Ensure that the Docker socket file is owned by root and has permissions set to 660."
            Expected output:
            {{
                "element1": {{
                    "name": "Docker socket file",
                    "requirements": [
                        "The Docker socket file must be owned by root.",
                        "The Docker socket file must have permissions set to 660."
                    ]
                }}
            }}

            EXAMPLE 2
            Input section:
            "Ensure that the Docker daemon logging level is set to info. The Docker daemon configuration file must be owned by root. The permissions on the configuration file must be set to 644."
            Expected output:
            {{
                "element1": {{
                    "name": "Docker daemon logging level",
                    "requirements": [
                        "The Docker daemon logging level must be set to info."
                    ]
                }},
                "element2": {{
                    "name": "Docker daemon configuration file",
                    "requirements": [
                        "The Docker daemon configuration file must be owned by root.",
                        "The Docker daemon configuration file must have permissions set to 644."
                    ]
                }}
            }}

            EXAMPLE 3
            Input section:
            "Ensure that inter-container communication is restricted. To verify this setting, run the command: docker network inspect bridge. If inter-container communication is enabled, disable it in the Docker daemon configuration."
            Expected output:
            {{
                "element1": {{
                    "name": "Inter-container communication configuration",
                    "requirements": [
                        "Inter-container communication must be restricted."
                    ]
                }}
            }}

            EXAMPLE 4
            Input section:
            "Ensure that containers are configured to use a read-only root filesystem. Verify this by inspecting the container configuration. If the root filesystem is writable, recreate the container with the read-only option enabled."
            Expected output:
            {{
                "element1": {{
                    "name": "Container root filesystem",
                    "requirements": [
                        "Containers must be configured to use a read-only root filesystem."
                    ]
                }}
            }}

            EXAMPLE 5
            Input section:
            "The Docker daemon should be configured securely. Implement appropriate security measures and follow organizational security policies."
            Expected output:
            {{}}

            Follow the extraction and formatting patterns demonstrated above. These examples illustrate the expected approach; do not copy their KDEs or requirements into the actual output unless they are supported by the actual INPUT SECTION.

        FINAL REASONING INSTRUCTIONS:
        Before producing the final answer, carefully think through the entire INPUT SECTION.
        Evaluate the possible KDEs, determine which statements represent actual security requirements, identify relationships between requirements and data elements, and check for duplicates or unsupported assumptions.
        Review your conclusions and correct any inconsistencies before generating the JSON.
        Your reasoning is for internal analysis only. Do not include reasoning traces, explanations, intermediate results, or analysis in the response.
        Return ONLY the final JSON object.
        
        INPUT SECTION:
        {COT_section}
    """

    return COT_prompt

"""
Create a function that uses each of the constructed prompts to identify key data elements (KDEs) in the two input documents. Your function must use the Gemma-3-1B LLM. One KDE can map to multiple requirements. As output, the function will generate a nested dictionary will the following fields:
- element1:
  - name:
  - requirements: 
    - req1
    - req2 
    - req3 
Save the generated output in a YAML file. For the two requirements documents you must generate two separate YAML files. Make sure the file names of the two YAML files include the names of the two input documents. For example, sth. like cis-r1-kdes.yaml.
Input:  Dictionary -> Mapping of a document to a mapping of sections and its title and content.
        Text Generation Pipeline -> Pipeline used to call Gemma model.
        Integer -> Maximum number of tokens that gemma can generate as output. Defaults to 1024.
        Integer -> Number of batches that Gemma can do at a time. Defaults to 4.
        String -> Folder in which the YAML files will be placed. Defaults to the current directory where main is called.
Output: Dicitionary -> Mapping of each document to a dictionary mapping to a prompt name and a dictionary mapping an element to a a name or requirements.

Takes in sections of a PDF document and creates a prompt for each one. Takes the output of the Gemma calls and combines them into one dictionary for each prompt and one for the whole document.
Returns a nested dictionary for each prompt and creates a YAML file for each document.
"""
def extract_kdes(extracted_documents: dict[str, dict[str, dict[str, str]]], pipe: TextGenerationPipeline, max_new_tokens: int, batch_size: int, output_folder_name: str = "") -> tuple[dict[str, dict[str, dict[str, dict[str, str | list[str]]]]], str, str]:
    results = {}
    prompts = [zero_shot_prompt, few_shot_prompt, chain_of_thought_prompt]
    yamls = []
    
    for document_name, document_sections in extracted_documents.items():
        results[document_name] = {}
        document_kdes = {}
        
        for prompt_function in prompts:
            # Prompting generation for Gemma
            prompt_kdes = {}
            section_numbers = []
            messages_list = []

            for document_section_number, section_data in document_sections.items():
                section_text = (f"Section: {document_section_number}\nTitle: {section_data['title']}\nContent:\n{section_data['content']}")
                messages_list.append([{"role": "user", "content": prompt_function(section_text)}])
                section_numbers.append(document_section_number)

            dataset = Dataset.from_dict({
                "section_number": section_numbers,
                "messages": messages_list
            })
            outputs = pipe(KeyDataset(dataset, "messages"), batch_size = batch_size, max_new_tokens = max_new_tokens, do_sample=False)

            # Mapping of the output to unique elements
            for section_number, output in zip(section_numbers, outputs):
                response = output[0]["generated_text"][-1]["content"].strip()
                response = sub(r"^```(?:json)?\s*|\s*```$", "", response.strip(), flags=IGNORECASE)

                try:
                    kde_data = loads(response)

                    if not isinstance(kde_data, dict):
                        new_key_wrong = f"element{len(prompt_kdes) + 1}"
                        prompt_kdes[new_key_wrong] = {
                            "name": str(section_number),
                            "requirements": []
                        }
                        continue

                except JSONDecodeError:
                    new_key_error = f"element{len(prompt_kdes) + 1}"
                    prompt_kdes[new_key_error] = {
                        "name": str(section_number),
                        "requirements": []
                    }
                    continue

                for element in kde_data.values():
                    if not isinstance(element, dict):
                        new_key_not_dict = f"element{len(prompt_kdes) + 1}"
                        prompt_kdes[new_key_not_dict] = {
                            "name": str(section_number),
                            "requirements": []
                        }
                        break

                    name = element.get("name")
                    requirements = element.get("requirements", [])

                    if not name:
                        continue

                    normalized_name = name.strip().lower()
                    prompt_existing_key = next((prompt_key for prompt_key, prompt_value in prompt_kdes.items() if prompt_value["name"].strip().lower() == normalized_name), None)
                    document_existing_key = next((document_key for document_key, document_value in document_kdes.items() if document_value["name"].strip().lower() == normalized_name), None)

                    if prompt_existing_key is None:
                        new_prompt_key = f"element{len(prompt_kdes) + 1}"
                        prompt_kdes[new_prompt_key] = {
                            "name": name.strip(),
                            "requirements": []
                        }
                        prompt_existing_key = new_prompt_key

                    if document_existing_key is None:
                        new_document_key = f"element{len(document_kdes) + 1}"
                        document_kdes[new_document_key] = {
                            "name": name.strip(),
                            "requirements": []
                        }
                        document_existing_key = new_document_key

                    existing_prompt_requirements = {prompt_req.strip().lower() for prompt_req in prompt_kdes[prompt_existing_key]["requirements"]}
                    existing_document_requirements = {document_req.strip().lower() for document_req in document_kdes[document_existing_key]["requirements"]}

                    for requirement in requirements:
                        if not isinstance(requirement, str):
                            continue

                        requirement = requirement.strip()

                        if requirement and requirement.lower() not in existing_prompt_requirements:
                            prompt_kdes[prompt_existing_key]["requirements"].append(requirement)
                            existing_prompt_requirements.add(requirement.lower())

                        if requirement and requirement.lower() not in existing_document_requirements:
                            document_kdes[document_existing_key]["requirements"].append(requirement)
                            existing_document_requirements.add(requirement.lower())

            results[document_name][prompt_function.__name__] = prompt_kdes

        # Creates new YAML files for the generated output.
        document_split = split(r"[.-]", document_name)
        document_split.pop(0)
        document_split.pop(-1)
        document_split[-1] = document_split[-1].replace("v", "r")
        document_split.append("kdes")

        if output_folder_name:
            pwd_yaml_directory = Path(output_folder_name)

        else:
            pwd_yaml_directory = Path.cwd()

        pwd_yaml_directory.mkdir(parents=True, exist_ok=True)
        filename = pwd_yaml_directory / ("-".join(document_split) + ".yaml")

        with open(filename, "w", encoding="utf-8") as yaml_file:
            safe_dump(document_kdes, yaml_file, sort_keys=False, allow_unicode=True, indent=4)

        yamls.append(filename.name)

    return results, yamls[0], yamls[1]

"""
Create a function that automatically collects the output all LLMs and dumps the output in a TEXT file. The file needs to be formatted as follows:
*LLM Name* 
...
*Prompt Used*
...
*Prompt Type*
...
*LLM Output*
...
Input:  Dictionary -> Mapping of each document to a dictionary mapping to a prompt name and a dictionary mapping an element to a a name or requirements.
        String -> Name of the folder into whcih the text files will be made. Defaults to a subfolder of where this file is named outputs.
Output: None -> Creates a TXT file.

Takes in the mapping of elements of created by Gemma and outputs a text file naming the LLM, prompt, prompt type, and LLM output.
"""
def text_dump(dictionary : dict[str, dict[str, dict[str, dict[str, str | list[str]]]]], output_folder_name : str = "outputs") -> None:
    prompts_mapping = {
        "zero_shot_prompt": zero_shot_prompt,
        "few_shot_prompt": few_shot_prompt,
        "chain_of_thought_prompt": chain_of_thought_prompt
    }
    
    for each_document in dictionary:
        for prompt_name in dictionary[each_document]:
            text = f"*LLM Name*\ngoogle/gemma-3-1b-it\n\n"
            prompt_used = prompts_mapping.get(prompt_name)
            text += f"*Prompt Used*\n{prompt_used('Each individual section of the Recommendation section of the document')}\n"
            text += f"*Prompt Type*\n{prompt_name.replace('_', ' ')}\n\n"
            text += f"*LLM Output*\n"

            for KD_element in dictionary[each_document][prompt_name]:
                text += f"{KD_element}: {{\n\t'name': {dictionary[each_document][prompt_name][KD_element]['name']},\n\t'requirements': [\n"

                for KDE_requriment in dictionary[each_document][prompt_name][KD_element]['requirements']:
                    text += f"\t\t'{KDE_requriment}',\n"

                text += f"]}},\n"

            text_directory = Path.cwd() / output_folder_name
            text_directory.mkdir(parents=True, exist_ok=True)

            with open(text_directory / f"{each_document.removesuffix('.pdf')}_{prompt_name}.txt", 'w', encoding='utf-8') as text_file:
                text_file.write(text)

def extractor(path1: str, path2: str, tokens: int, batch: int) -> tuple[str, str]:
    # Extract sections from documents
    sections_from_passed_documents = extract_text_from_two_pdfs(path1, path2)
    #Create Gemma pipeline
    pipe = pipeline("text-generation", model="google/gemma-3-1b-it", device_map="auto", dtype="auto", token=getenv("HF_TOKEN"))
    # Find the KDEs created by Gemma and output YAML files
    KDEs_found_in_documents, ret_yaml1, ret_yaml2 = extract_kdes(sections_from_passed_documents, pipe, tokens, batch)
    # Output results into TXT files
    text_dump(KDEs_found_in_documents)
    return ret_yaml1, ret_yaml2