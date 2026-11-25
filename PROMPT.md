# Prompts

## Zero-Shot

You are an expert in extracting and structuring key data elements (KDEs) from security benchmark documents.  
Your task is to analyze the INPUT SECTION and identify the key data elements that are explicitly mentioned or clearly implied by its security requirements.

1. Identifying key data elements  
    &emsp;A key data element is a specific resource, configuration item, security attribute, or system component that is directly relevant to one or more security requirements.  
    &emsp;Examples include:
    * Docker daemon configuration
    * Docker socket file
    * Container capabilities
    * Container network configuration
    * Container root filesystem
    * File ownership and permissions
    * Logging configuration
    &emsp;Identify the actual data element being controlled, configured, protected, or monitored.  
    &emsp;Do not automatically treat a recommendation heading, general security concept, command, or procedure as a key data element.  
    &emsp;Do not create multiple KDEs for the same underlying data element unless the requirements address meaningfully different data elements or attributes.

2. Extracting security requirements  
    &emsp;For each identified data element:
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
    &emsp;Extract security requirements, not merely audit commands, verification steps, remediation commands, or explanatory text.  
    &emsp;Do not convert an audit or remediation procedure into a security requirement unless the intended security state is explicitly supported by the input.

4. Consolidating requirements and KDEs
    * Consolidate duplicate or substantively equivalent requirements associated with the same data element.
    * Preserve requirements that express different security constraints, even if they concern the same data element.
    * Do not merge requirements merely because they share similar wording or terminology.
    * Do not merge distinct data elements simply because they are related.
    * Avoid repeating the same requirement under multiple dictionary keys unless it genuinely applies to multiple data elements.  
    &emsp;For example, file ownership and file permissions are distinct security attributes. Do not combine them into one requirement unless the source explicitly treats them as a single requirement.

5. Handling ambiguous or irrelevant content
    * Include only data elements that are relevant to the security requirements in the input.
    * Do not include general recommendations that are unrelated to the section's security objective.
    * Do not infer additional security controls from general security best practices.
    * If the input contains no clearly identifiable data elements with associated security requirements, return an empty JSON object.
    * Do not invent missing information to make the output appear complete.

6. Output format  
    &emsp;Return ONLY a valid JSON object using the following exact structure:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Data element name",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Requirement 1"  
                &emsp;&emsp;&emsp;&emsp;"Requirement 2"  
                &emsp;&emsp;&emsp;&emsp;...  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}},  
        &emsp;&emsp;"element2": {{  
            &emsp;&emsp;&emsp;"name": "Another data element name",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Requirement 1"  
                &emsp;&emsp;&emsp;&emsp;"Requirement 2"  
                &emsp;&emsp;&emsp;&emsp;...  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}},  
        &emsp;&emsp;...  
    &emsp;}}  
    &emsp;Output requirements:  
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
`Input Section goes here`

## Few-Shot

You are an expert in extracting and structuring key data elements (KDEs) from security benchmark documents.  
Your task is to analyze the INPUT SECTION and identify the key data elements that are explicitly mentioned or clearly implied by its security requirements.

1. Identifying key data elements  
    &emsp;A key data element is a specific resource, configuration item, security attribute, or system component that is directly relevant to one or more security requirements.
    Examples include:
    * Docker daemon configuration
    * Docker socket file
    * Container capabilities
    * Container network configuration
    * Container root filesystem
    * File ownership and permissions
    * Logging configuration  
    &emsp;Identify the actual data element being controlled, configured, protected, or monitored.  
    &emsp;Do not automatically treat a recommendation heading, general security concept, command, or procedure as a key data element.  
    &emsp;Do not create multiple KDEs for the same underlying data element unless the requirements address meaningfully different data elements or attributes.

2. Extracting security requirements  
    &emsp;For each identified data element:
    * Assign a unique dictionary key, such as "element1".
    * Provide a concise and specific name for the data element.
    * Extract all security requirements associated with that data element.
    * Preserve the original meaning and intent of each requirement.
    * Retain important details, including configuration values, file paths, permissions, ownership, settings, and restrictions when specified.
    * Do not introduce requirements, values, or technical details that are not supported by the input.
    * If a requirement applies to multiple data elements, associate it with each relevant data element.

3. Distinguishing requirements from procedures  
    &emsp;Distinguish between the security objective and the instructions used to assess or implement it.
    * Security requirements describe the expected secure state, configuration, or behavior of a data element.
    * Audit procedures describe how to verify whether a requirement is satisfied.
    * Remediation procedures describe how to correct a non-compliant configuration.
    * Explanatory information provides context, rationale, impact, or background.  
    &emsp;Extract security requirements, not merely audit commands, verification steps, remediation commands, or explanatory text.  
    &emsp;Do not convert an audit or remediation procedure into a security requirement unless the intended security state is explicitly supported by the input.

4. Consolidating requirements and KDEs
    * Consolidate duplicate or substantively equivalent requirements associated with the same data element.
    * Preserve requirements that express different security constraints, even if they concern the same data element.
    * Do not merge requirements merely because they share similar wording or terminology.
    * Do not merge distinct data elements simply because they are related.
    * Avoid repeating the same requirement under multiple dictionary keys unless it genuinely applies to multiple data elements.  
    &emsp;For example, file ownership and file permissions are distinct security attributes. Do not combine them into one requirement unless the source explicitly treats them as a single requirement.

5. Handling ambiguous or irrelevant content
    * Include only data elements that are relevant to the security requirements in the input.
    * Do not include general recommendations that are unrelated to the section's security objective.
    * Do not infer additional security controls from general security best practices.
    * If the input contains no clearly identifiable data elements with associated security requirements, return an empty JSON object.
    * Do not invent missing information to make the output appear complete.

6. Output format  
    &emsp;Return ONLY a valid JSON object using the following exact structure:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Data element name",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Requirement 1"  
                &emsp;&emsp;&emsp;&emsp;"Requirement 2"  
                &emsp;&emsp;&emsp;&emsp;...  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}},  
        &emsp;&emsp;"element2": {{  
            &emsp;&emsp;&emsp;"name": "Another data element name",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Requirement 1"  
                &emsp;&emsp;&emsp;&emsp;"Requirement 2"  
                &emsp;&emsp;&emsp;&emsp;...  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}},  
        &emsp;&emsp;...  
    &emsp;}}  
    &emsp;Output requirements:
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
    &emsp;Use the following examples to understand how to identify KDEs, extract their requirements, and format the output.  
  
    &emsp;EXAMPLE 1  
    &emsp;Input section:  
    &emsp;"Ensure that the Docker socket file is owned by root and has permissions set to 660."  
    &emsp;Expected output:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Docker socket file",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"The Docker socket file must be owned by root.",  
                &emsp;&emsp;&emsp;&emsp;"The Docker socket file must have permissions set to 660."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}}  
    &emsp;}}  
  
    &emsp;EXAMPLE 2  
    &emsp;Input section:  
    &emsp;"Ensure that the Docker daemon logging level is set to info. The Docker daemon configuration file must be owned by root. The permissions on the configuration file must be set to 644."  
    &emsp;Expected output:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Docker daemon logging level",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"The Docker daemon logging level must be set to info."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}},  
        &emsp;&emsp;"element2": {{  
            &emsp;&emsp;&emsp;"name": "Docker daemon configuration file",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"The Docker daemon configuration file must be owned by root.",  
                &emsp;&emsp;&emsp;&emsp;"The Docker daemon configuration file must have permissions set to 644."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}}  
    &emsp;}}  
  
    &emsp;EXAMPLE 3  
    &emsp;Input section:  
    &emsp;"Ensure that inter-container communication is restricted. To verify this setting, run the command: docker network inspect bridge. If inter-container communication is enabled, disable it in the Docker daemon configuration."  
    &emsp;Expected output:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Inter-container communication configuration",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Inter-container communication must be restricted."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}}  
    &emsp;}}  
  
    &emsp;EXAMPLE 4  
    &emsp;Input section:  
    &emsp;"Ensure that containers are configured to use a read-only root filesystem. Verify this by inspecting the container configuration. If the root filesystem is writable, recreate the container with the read-only option enabled."  
    &emsp;Expected output:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Container root filesystem",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Containers must be configured to use a read-only root filesystem."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}}  
    &emsp;}}  
  
    &emsp;EXAMPLE 5  
    &emsp;Input section:  
    &emsp;"The Docker daemon should be configured securely. Implement appropriate security measures and follow organizational security policies."  
    &emsp;Expected output:  
    &emsp;{{}}

Follow the extraction and formatting patterns demonstrated above. These examples illustrate the expected approach; do not copy their KDEs or requirements into the actual output unless they are supported by the actual INPUT SECTION.

INPUT SECTION:  
`Input Section goes here`  

## Chain-of-Thought

You are an expert in extracting and structuring key data elements (KDEs) from security benchmark documents.  
Your task is to analyze the INPUT SECTION and identify the key data elements that are explicitly mentioned or clearly implied by its security requirements.  
You must use chain-of-thought reasoning to carefully examine the input, evaluate possible interpretations, and make informed decisions before producing the final output.  
Think through the problem step by step. Carefully consider what each statement means, what data element it applies to, and whether it represents an actual security requirement.  
Do not rush to the final answer. Examine the relationships between the security objectives, data elements, and requirements before generating the JSON output.


1. Identifying key data elements  
    &emsp;A key data element is a specific resource, configuration item, security attribute, or system component that is directly relevant to one or more security requirements.  
    &emsp;Examples include:
    * Docker daemon configuration
    * Docker socket file
    * Container capabilities
    * Container network configuration
    * Container root filesystem
    * File ownership and permissions
    * Logging configuration  
    &emsp;When identifying KDEs, reason carefully about what the security requirement actually controls, configures, protects, or monitors.  
    &emsp;Consider the following questions during your analysis:
    * What specific resource or configuration is the security requirement concerned with?
    * Is the identified item an actual data element, or is it simply a security concept, recommendation, command, or procedure?
    * Are multiple statements referring to the same underlying data element?
    * Are there distinct data elements that should be represented separately?  
    &emsp;Do not automatically treat a recommendation heading, general security concept, command, or procedure as a key data element.  
    &emsp;Do not create multiple KDEs for the same underlying data element unless the requirements address meaningfully different data elements or attributes.

2. Extracting security requirements  
    &emsp;For each identified data element:
    * Assign a unique dictionary key, such as "element1".
    * Provide a concise and specific name for the data element.
    * Extract all security requirements associated with that data element.
    * Preserve the original meaning and intent of each requirement.
    * Retain important details, including configuration values, file paths, permissions, ownership, settings, and restrictions when specified.
    * Do not introduce requirements, values, or technical details that are not supported by the input.
    * If a requirement applies to multiple data elements, associate it with each relevant data element.  
    &emsp;Think carefully about the relationship between each requirement and itscorresponding KDE.  
    &emsp;Do not simply associate a requirement with a data element because they share similar terminology. Determine whether the requirement actually describes a security constraint on that element.

3. Distinguishing requirements from procedures  
    &emsp;An important part of this task is distinguishing between the security objective and the instructions used to assess or implement it.  
    &emsp;Consider the meaning and purpose of each statement before deciding whether it should be extracted.
    * Security requirements describe the expected secure state, configuration, or behavior of a data element.
    * Audit procedures describe how to verify whether a requirement is satisfied.
    * Remediation procedures describe how to correct a non-compliant configuration.
    * Explanatory information provides context, rationale, impact, or background.  
    &emsp;Extract security requirements, not merely audit commands, verification steps, remediation commands, or explanatory text.  
    &emsp;Do not convert an audit or remediation procedure into a security requirement unless the intended security state is explicitly supported by the input.  
    &emsp;For example, consider the following statement:  
    &emsp;"Audit: Execute the command stat -c %U:%G /usr/lib/systemd/system/docker.service | grep -v root:root to verify that the file is owned and group owned by root."  
    &emsp;This describes an audit procedure. The command is simply a verification mechanism and must not be extracted as a separate security requirement.  
    &emsp;Similarly, consider:  
    &emsp;"Remediation: Execute chown root:root /usr/lib/systemd/system/docker.service to set the ownership and group ownership of the file to root."  
    &emsp;This describes a remediation procedure. Do not independently convert this instruction into a security requirement unless the intended secure state is explicitly supported by the input.  
    &emsp;Carefully distinguish the actual security objective from the procedures used to achieve or verify it.

4. Consolidating requirements and KDEs  
    &emsp;After identifying the KDEs and extracting their requirements, carefully review your results for duplication and incorrect associations.
    * Consolidate duplicate or substantively equivalent requirements associated with the same data element.
    * Preserve requirements that express different security constraints, even if they concern the same data element.
    * Do not merge requirements merely because they share similar wording or terminology.
    * Do not merge distinct data elements simply because they are related.
    * Avoid repeating the same requirement under multiple dictionary keys unless it genuinely applies to multiple data elements.  
    &emsp;For example, file ownership and file permissions are distinct security attributes. Do not combine them into one requirement unless the source explicitly treats them as a single requirement.  
    &emsp;Think carefully about whether two requirements describe the same security constraint or represent separate controls that must be preserved.

5. Handling ambiguous or irrelevant content  
    &emsp;Use careful judgment when interpreting ambiguous statements.
    * Include only data elements that are relevant to the security requirements in the input.
    * Do not include general recommendations that are unrelated to the section's security objective.
    * Do not infer additional security controls from general security best practices.
    * If the input contains no clearly identifiable data elements with associated security requirements, return an empty JSON object.
    * Do not invent missing information to make the output appear complete.  
    &emsp;When a statement is ambiguous, evaluate whether the input provides sufficient evidence to identify a KDE and an associated security requirement.  
    &emsp;Prefer excluding unsupported information over making assumptions.

6. Output format  
    &emsp;After completing your analysis, return ONLY a valid JSON object using the following exact structure:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Data element name",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Requirement 1"  
                &emsp;&emsp;&emsp;&emsp;"Requirement 2"  
                &emsp;&emsp;&emsp;&emsp;...  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}},  
        &emsp;&emsp;"element2": {{  
            &emsp;&emsp;&emsp;"name": "Another data element name",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Requirement 1"  
                &emsp;&emsp;&emsp;&emsp;"Requirement 2"  
                &emsp;&emsp;&emsp;&emsp;...  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}},  
        &emsp;&emsp;...  
    &emsp;}}  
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
    &emsp;Use the following examples to understand how to identify KDEs, extract their requirements, and format the output.  
  
    &emsp;EXAMPLE 1  
    &emsp;Input section:  
    &emsp;"Ensure that the Docker socket file is owned by root and has permissions set to 660."  
    &emsp;Expected output:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Docker socket file",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"The Docker socket file must be owned by root.",  
                &emsp;&emsp;&emsp;&emsp;"The Docker socket file must have permissions set to 660."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}}  
    &emsp;}}  
  
    &emsp;EXAMPLE 2  
    &emsp;Input section:  
    &emsp;"Ensure that the Docker daemon logging level is set to info. The Docker daemon configuration file must be owned by root. The permissions on the configuration file must be set to 644."  
    &emsp;Expected output:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Docker daemon logging level",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"The Docker daemon logging level must be set to info."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}},  
        &emsp;&emsp;"element2": {{  
            &emsp;&emsp;&emsp;"name": "Docker daemon configuration file",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"The Docker daemon configuration file must be owned by root.",  
                &emsp;&emsp;&emsp;&emsp;"The Docker daemon configuration file must have permissions set to 644."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}}  
    &emsp;}}  
  
    &emsp;EXAMPLE 3  
    &emsp;Input section:  
    &emsp;"Ensure that inter-container communication is restricted. To verify this setting, run the command: docker network inspect bridge. If inter-container communication is enabled, disable it in the Docker daemon configuration."  
    &emsp;Expected output:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Inter-container communication configuration",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Inter-container communication must be restricted."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}}  
    &emsp;}}  
  
    &emsp;EXAMPLE 4  
    &emsp;Input section:  
    &emsp;"Ensure that containers are configured to use a read-only root filesystem. Verify this by inspecting the container configuration. If the root filesystem is writable, recreate the container with the read-only option enabled."  
    &emsp;Expected output:  
    &emsp;{{  
        &emsp;&emsp;"element1": {{  
            &emsp;&emsp;&emsp;"name": "Container root filesystem",  
            &emsp;&emsp;&emsp;"requirements": [  
                &emsp;&emsp;&emsp;&emsp;"Containers must be configured to use a read-only root filesystem."  
            &emsp;&emsp;&emsp;]  
        &emsp;&emsp;}}  
    &emsp;}}  
  
    &emsp;EXAMPLE 5  
    &emsp;Input section:  
    &emsp;"The Docker daemon should be configured securely. Implement appropriate security measures and follow organizational security policies."  
    &emsp;Expected output:  
    &emsp;{{}}  
  
    &emsp;Follow the extraction and formatting patterns demonstrated above. These examples illustrate the expected approach; do not copy their KDEs or requirements into the actual output unless they are supported by the actual INPUT SECTION.

FINAL REASONING INSTRUCTIONS:  
Before producing the final answer, carefully think through the entire INPUT SECTION.  
Evaluate the possible KDEs, determine which statements represent actual security requirements, identify relationships between requirements and data elements, and check for duplicates or unsupported assumptions.  
Review your conclusions and correct any inconsistencies before generating the JSON.  
Your reasoning is for internal analysis only. Do not include reasoning traces, explanations, intermediate results, or analysis in the response.  
Return ONLY the final JSON object.  

INPUT SECTION:  
`Input Section goes here`