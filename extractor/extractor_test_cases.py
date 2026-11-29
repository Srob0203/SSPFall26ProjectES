from extractor.extractor import extract_text_from_two_pdfs, zero_shot_prompt, few_shot_prompt, chain_of_thought_prompt, extract_kdes, text_dump
from pathlib import Path
from transformers import pipeline
from unittest import TestCase, TestLoader, TextTestRunner

<<<<<<< HEAD
"""
The expected partition of sections based on the test PDFs.
"""
expected_extracted_text = {
    'docker-cis-v0Test.pdf': {
        '1.1.1': {
            'title': 'Ensure a separate partition for containers has been created',
            'content': '(Manual)\nProfile Applicability:\nLevel 1 - Docker - Linux\nDescription:\nAll Docker containers and their data and metadata is stored under /var/lib/docker\ndirectory. By default, /var/lib/docker should be mounted under either the / or /var\npartitions dependent on how the Linux operating system in use is configured.\nRationale:\nDocker depends on /var/lib/docker as the default directory where all Docker related\nfiles, including the images, are stored. This directory could fill up quickly causing both\nDocker and the host to become unusable. For this reason, you should create a separate\npartition (logical volume) for storing Docker files.\nImpact:\nNone.\nAudit:\nAt the Docker host execute one of the below commands:\ngrep \'/var/lib/docker\\s\' /proc/mounts\nThis should return the partition details for the /var/lib/docker mountpoint.\nmountpoint -- "$(docker info -f \'{{ .DockerRootDir }}\')"\nThis should return whether the configured root directory is a mount point.\nRemediation:\nFor new installations, you should create a separate partition for the /var/lib/docker\nmount point. For systems which have already been installed, you should use the Logical\nVolume Manager (LVM) within Linux to create a new partition.\nDefault Value:\nBy default, /var/lib/docker is mounted under the / or /var partitions dependent on\nhow the OS is configured.\nReferences:\n1. https://www.projectatomic.io/docs/docker-storage-recommendation/\n2. https://docs.docker.com/storage/'},
        '1.1.2': {
            'title': 'Ensure only trusted users are allowed to control Docker',
            'content': 'daemon (Manual)\nProfile Applicability:\nLevel 1 - Docker - Linux\nDescription:\nThe Docker daemon currently requires access to the Docker socket which is, by default,\nowned by the user root and the group docker.\nRationale:\nDocker allows you to share a directory between the Docker host and a guest container\nwithout limiting the access rights of the container. This means that you can start a\ncontainer and map the / directory on your host to the container. The container would\nthen be able to modify your host file system without any restrictions. This means that\nyou could gain elevated privileges simply by being a member of the docker group and\nsubsequently start a container which maps the root / directory on the host.\nImpact:\nProvided the proceeding instructions are implemented, rights to build and execute\ncontainers as normal user would be restricted.\nAudit:\nExecute the following command on the docker host and ensure that only trusted users\nare members of the docker group.\ngetent group docker\nRemediation:\nYou should remove any untrusted users from the docker group. Additionally, you should\nnot create a mapping of sensitive directories from the host to container volumes.\nDefault Value:\nNot Applicable\nReferences:\n1. https://docs.docker.com/engine/security/#docker-daemon-attack-surface\n2. http://www.projectatomic.io/blog/2015/08/why-we-dont-let-non-root-users-run-\ndocker-in-centos-fedora-or-rhel/'}},
    'docker-cis-v1Test.pdf': {
        '1.1.1': {
            'title': 'Ensure a separate partition for containers has been created',
            'content': '(Manual)\nProfile Applicability:\nLevel 1 - Docker - Linux\nDescription:\nAll Docker containers and their data and metadata is stored under /var/lib/docker\ndirectory. By default, /var/lib/docker should be mounted under either the / or /var\npartitions dependent on how the Linux operating system in use is configured.\nRationale:\nDocker depends on /var/lib/docker as the default directory where all Docker related\nfiles, including the images, are stored. This directory could fill up quickly causing both\nDocker and the host to become unusable. For this reason, you should create a separate\npartition (logical volume) for storing Docker files.\nImpact:\nNone.\nAudit:\nAt the Docker host execute one of the below commands:\ngrep \'/var/lib/docker\\s\' /proc/mounts\nThis should return the partition details for the /var/lib/docker mountpoint.\nmountpoint -- "$(docker info -f \'{{ .DockerRootDir }}\')"\nThis should return whether the configured root directory is a mount point.\nRemediation:\nFor new installations, you should create a separate partition for the /var/lib/docker\nmount point. For systems which have already been installed, you should use the Logical\nVolume Manager (LVM) within Linux to create a new partition.\nDefault Value:\nBy default, /var/lib/docker is mounted under the / or /var partitions dependent on\nhow the OS is configured.\nReferences:\n1. https://www.projectatomic.io/docs/docker-storage-recommendation/\n2. https://docs.docker.com/storage/'},
        '1.1.2': {
            'title': 'Ensure only trusted users are allowed to control Docker',
            'content': 'daemon (Manual)\nProfile Applicability:\nLevel 1 - Docker - Linux\nDescription:\nThe Docker daemon currently requires access to the Docker socket which is, by default,\nowned by the user root and the group docker.\nRationale:\nDocker allows you to share a directory between the Docker host and a guest container\nwithout limiting the access rights of the container. This means that you can start a\ncontainer and map the / directory on your host to the container. The container would\nthen be able to modify your host file system without any restrictions. This means that\nyou could gain elevated privileges simply by being a member of the docker group and\nsubsequently start a container which maps the root / directory on the host.\nImpact:\nProvided the proceeding instructions are implemented, rights to build and execute\ncontainers as normal user would be restricted.\nAudit:\nExecute the following command on the docker host and ensure that only trusted users\nare members of the docker group.\ngetent group docker\nRemediation:\nYou should remove any untrusted users from the docker group. Additionally, you\nshould not create a mapping of sensitive directories from the host to container volumes.\nDefault Value:\nNot Applicable\nReferences:\n1. https://docs.docker.com/engine/security/#docker-daemon-attack-surface\n2. http://www.projectatomic.io/blog/2015/08/why-we-dont-let-non-root-users-run-\ndocker-in-centos-fedora-or-rhel/'}}}
=======
def extract_text_test():
    test_path1 = f"extractor/docker-cis-v0Test.pdf"
    test_path2 = f"extractor/docker-cis-v1Test.pdf"
    expected_result = {
        'extractor/docker-cis-v0Test.pdf': {
                '1.1.1': {
                    'title': 'Ensure a separate partition for containers has been created',
                    'content': '(Manual)\nProfile Applicability:\nLevel 1 - Docker - Linux\nDescription:\nAll Docker containers and their data and metadata is stored under /var/lib/docker\ndirectory. By default, /var/lib/docker should be mounted under either the / or /var\npartitions dependent on how the Linux operating system in use is configured.\nRationale:\nDocker depends on /var/lib/docker as the default directory where all Docker related\nfiles, including the images, are stored. This directory could fill up quickly causing both\nDocker and the host to become unusable. For this reason, you should create a separate\npartition (logical volume) for storing Docker files.\nImpact:\nNone.\nAudit:\nAt the Docker host execute one of the below commands:\ngrep \'/var/lib/docker\\s\' /proc/mounts\nThis should return the partition details for the /var/lib/docker mountpoint.\nmountpoint -- "$(docker info -f \'{{ .DockerRootDir }}\')"\nThis should return whether the configured root directory is a mount point.\nRemediation:\nFor new installations, you should create a separate partition for the /var/lib/docker\nmount point. For systems which have already been installed, you should use the Logical\nVolume Manager (LVM) within Linux to create a new partition.\nDefault Value:\nBy default, /var/lib/docker is mounted under the / or /var partitions dependent on\nhow the OS is configured.\nReferences:\n1. https://www.projectatomic.io/docs/docker-storage-recommendation/\n2. https://docs.docker.com/storage/'},
                '1.1.2': {
                    'title': 'Ensure only trusted users are allowed to control Docker',
                    'content': 'daemon (Manual)\nProfile Applicability:\nLevel 1 - Docker - Linux\nDescription:\nThe Docker daemon currently requires access to the Docker socket which is, by default,\nowned by the user root and the group docker.\nRationale:\nDocker allows you to share a directory between the Docker host and a guest container\nwithout limiting the access rights of the container. This means that you can start a\ncontainer and map the / directory on your host to the container. The container would\nthen be able to modify your host file system without any restrictions. This means that\nyou could gain elevated privileges simply by being a member of the docker group and\nsubsequently start a container which maps the root / directory on the host.\nImpact:\nProvided the proceeding instructions are implemented, rights to build and execute\ncontainers as normal user would be restricted.\nAudit:\nExecute the following command on the docker host and ensure that only trusted users\nare members of the docker group.\ngetent group docker\nRemediation:\nYou should remove any untrusted users from the docker group. Additionally, you should\nnot create a mapping of sensitive directories from the host to container volumes.\nDefault Value:\nNot Applicable\nReferences:\n1. https://docs.docker.com/engine/security/#docker-daemon-attack-surface\n2. http://www.projectatomic.io/blog/2015/08/why-we-dont-let-non-root-users-run-\ndocker-in-centos-fedora-or-rhel/'}},
        'extractor/docker-cis-v1Test.pdf': {
                '1.1.1': {
                    'title': 'Ensure a separate partition for containers has been created',
                    'content': '(Manual)\nProfile Applicability:\nLevel 1 - Docker - Linux\nDescription:\nAll Docker containers and their data and metadata is stored under /var/lib/docker\ndirectory. By default, /var/lib/docker should be mounted under either the / or /var\npartitions dependent on how the Linux operating system in use is configured.\nRationale:\nDocker depends on /var/lib/docker as the default directory where all Docker related\nfiles, including the images, are stored. This directory could fill up quickly causing both\nDocker and the host to become unusable. For this reason, you should create a separate\npartition (logical volume) for storing Docker files.\nImpact:\nNone.\nAudit:\nAt the Docker host execute one of the below commands:\ngrep \'/var/lib/docker\\s\' /proc/mounts\nThis should return the partition details for the /var/lib/docker mountpoint.\nmountpoint -- "$(docker info -f \'{{ .DockerRootDir }}\')"\nThis should return whether the configured root directory is a mount point.\nRemediation:\nFor new installations, you should create a separate partition for the /var/lib/docker\nmount point. For systems which have already been installed, you should use the Logical\nVolume Manager (LVM) within Linux to create a new partition.\nDefault Value:\nBy default, /var/lib/docker is mounted under the / or /var partitions dependent on\nhow the OS is configured.\nReferences:\n1. https://www.projectatomic.io/docs/docker-storage-recommendation/\n2. https://docs.docker.com/storage/'},
                '1.1.2': {
                    'title': 'Ensure only trusted users are allowed to control Docker',
                    'content': 'daemon (Manual)\nProfile Applicability:\nLevel 1 - Docker - Linux\nDescription:\nThe Docker daemon currently requires access to the Docker socket which is, by default,\nowned by the user root and the group docker.\nRationale:\nDocker allows you to share a directory between the Docker host and a guest container\nwithout limiting the access rights of the container. This means that you can start a\ncontainer and map the / directory on your host to the container. The container would\nthen be able to modify your host file system without any restrictions. This means that\nyou could gain elevated privileges simply by being a member of the docker group and\nsubsequently start a container which maps the root / directory on the host.\nImpact:\nProvided the proceeding instructions are implemented, rights to build and execute\ncontainers as normal user would be restricted.\nAudit:\nExecute the following command on the docker host and ensure that only trusted users\nare members of the docker group.\ngetent group docker\nRemediation:\nYou should remove any untrusted users from the docker group. Additionally, you\nshould not create a mapping of sensitive directories from the host to container volumes.\nDefault Value:\nNot Applicable\nReferences:\n1. https://docs.docker.com/engine/security/#docker-daemon-attack-surface\n2. http://www.projectatomic.io/blog/2015/08/why-we-dont-let-non-root-users-run-\ndocker-in-centos-fedora-or-rhel/'}}}
>>>>>>> main

"""
Testset for Task-1: Extractor
"""
class ExtractorTestCases(TestCase):
    def test_extract_text_from_two_pdfs(self):
        test_path1 = f"extractor\\docker-cis-v0Test.pdf"
        test_path2 = f"extractor\\docker-cis-v1Test.pdf"
        self.assertEqual(extract_text_from_two_pdfs(test_path1, test_path2), expected_extracted_text)

    def test_zero_shot_prompt(self):
        expected_zero_prompt = f"""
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
        Section1
    """
        self.assertEqual(zero_shot_prompt("Section1"), expected_zero_prompt)

    def test_few_shot_prompt(self):
        expected_few_prompt = f"""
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
        Section1
    """
        self.assertEqual(few_shot_prompt("Section1"), expected_few_prompt)

    def test_chain_of_thought_prompt(self):
        expected_cot_prompt = f"""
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
        Section1
    """
        self.assertEqual(chain_of_thought_prompt("Section1"), expected_cot_prompt)

<<<<<<< HEAD
    def extract_kdes_test(self):
        yaml_filenames = ["cis-r0Test-kdes.yaml", "cis-r1Test-kdes.yaml"]

        for yaml_filename in yaml_filenames:
            yamlfile = Path("test_outputs\\" + yaml_filename)
            yamlfile.unlink(missing_ok=True)

        resultin_kdes = extract_kdes(expected_extracted_text, pipeline("text-generation", model="google/gemma-3-1b-it", device_map="auto", dtype="auto"), output_folder_name="test_outputs", iteration = "0Test")
        self.assertIsInstance(resultin_kdes, dict)

        for yaml_file in yaml_filenames:
            self.assertTrue(Path("test_outputs\\" + yaml_file).is_file(), yaml_file + " was not created")

    def test_text_dump(self):
        filenames = ["docker-cis-v0Test_zero_shot_prompt.txt", "docker-cis-v0Test_few_shot_prompt.txt", "docker-cis-v0Test_chain_of_thought_prompt.txt", "docker-cis-v1Test_zero_shot_prompt.txt", "docker-cis-v1Test_few_shot_prompt.txt", "docker-cis-v1Test_chain_of_thought_prompt.txt"]

        for file_name in filenames:
            text_file = Path("test_outputs\\" + file_name)
            text_file.unlink(missing_ok=True)

        example_kdes = {
            'docker-cis-v0Test.pdf': {
                'zero_shot_prompt': {
                    'element1': {
                        'name': 'Docker Root Partition',
                        'requirements': [
                            'Ensure a separate partition for containers has been created',
                            'Create a separate partition (logical volume) for storing Docker files.'
                        ]
                    },
                    'element2' : {
                        'name': 'Docker Daemon',
                        'requirements': [
                            'Only trusted users are allowed to control Docker.',
                            'The Docker daemon currently requires access to the Docker socket which is, by default, owned by the user root and the group docker.',
                            'Remove any untrusted users from the docker group.'
                        ]
                    }
                },
                'few_shot_prompt': {
                    'element1': {
                        'name': 'Docker socket file',
                        'requirements': [
                            'The Docker socket file must be owned by root.',
                            'The Docker socket file must have permissions set to 660.',
                        ]
                    }
                },
                'chain_of_thought_prompt': {
                    'element1': {
                        'name': 'Docker socket file',
                        'requirements': [
                            'The Docker socket file must be owned by root.',
                            'The Docker socket file must have permissions set to 660.',
                        ]
                    }
                }
            },
            'docker-cis-v1Test.pdf': {
                'zero_shot_prompt': {
                    'element1': {
                        'name': 'Docker Root Partition',
                        'requirements': [
                            'Ensure a separate partition for containers has been created',
                            'Create a separate partition (logical volume) for storing Docker files.'
                        ]
                    },
                    'element2': {
                        'name': 'Docker Daemon',
                        'requirements': [
                            'Only trusted users are allowed to control Docker.',
                            'The Docker daemon currently requires access to the Docker socket which is, by default, owned by the user root and the group docker.',
                            'Remove any untrusted users from the docker group.'
                        ]
                    }
                },
                'few_shot_prompt': {
                    'element1': {
                        'name': 'Docker socket file',
                        'requirements': [
                            'The Docker socket file must be owned by root.',
                            'The Docker socket file must have permissions set to 660.'
                        ]
                    }
                },
                'chain_of_thought_prompt': {
                    'element1': {
                        'name': 'Docker socket file',
                        'requirements': [
                            'The Docker socket file must be owned by root.',
                            'The Docker socket file must have permissions set to 660.',
                        ]
                    }
                }
            }
        }
        text_dump(example_kdes, output_folder_name="test_outputs")
        
        for filename in filenames:
            self.assertTrue(Path("test_outputs\\" + filename).is_file(), filename + " was not created")
=======
def extract_kdes_test():
    yaml_filenames = ["cis-r0Test-kdes.yaml", "cis-r1Test-kdes.yaml"]
    for yaml_filename in yaml_filenames:
        yamlfile = Path("test_outputs/" + yaml_filename)
        yamlfile.unlink(missing_ok=True)
    resultin_kdes = extract_kdes(extract_text_from_two_pdfs("extractor/docker-cis-v0Test.pdf", "extractor/docker-cis-v1Test.pdf"), pipeline("text-generation", model="google/gemma-3-1b-it", device_map="auto", dtype="auto"), output_folder_name="test_outputs")
    assert(isinstance(resultin_kdes, dict))
    for yaml_file in yaml_filenames:
        assert(Path("test_outputs/" + yaml_file).is_file())

def text_dump_test():
    filenames = ["docker-cis-v0Test_zero_shot_prompt.txt", "docker-cis-v0Test_few_shot_prompt.txt", "docker-cis-v0Test_chain_of_thought_prompt.txt", "docker-cis-v1Test_zero_shot_prompt.txt", "docker-cis-v1Test_few_shot_prompt.txt", "docker-cis-v1Test_chain_of_thought_prompt.txt"]
    for file_name in filenames:
        text_file = Path("test_outputs/" + file_name)
        text_file.unlink(missing_ok=True)
    text_dump(extract_kdes(extract_text_from_two_pdfs("extractor/docker-cis-v0Test.pdf", "extractor/docker-cis-v1Test.pdf"), pipeline("text-generation", model="google/gemma-3-1b-it", device_map="auto", dtype="auto"), output_folder_name="test_outputs"), output_folder_name="test_outputs")
    for filename in filenames:
        assert(Path("test_outputs/" + filename).is_file())
>>>>>>> main

def extractor_test():
    suite = TestLoader().loadTestsFromTestCase(ExtractorTestCases)
    TextTestRunner(verbosity=2).run(suite)