# CDCD
CIS Docker Change Detector is a tool that automatically detects changes in two CIS Docker Benchmark documents and execute a static analysis tool accordingly.
## Authors
Simone Roberts - 904339607 - spr0029@auburn.edu  
Enrique Nolasco Ortega - 904323916 - ezn0035@auburn.edu
## LLM
LLM Used for this Project: Gemma-3-1B
## Usage
CDCD.py [-h] [-t {Extractor,Comparator,Executor,All}] [-s] [-m MAXTOKENS] [-b BATCH] [-z ZIPSIZE] [-o OUTPUT] [path1] [path2] [path3]

path1 and path2 should point to the CIS Docker Benchmark. The file names should have the name format docker-cis-vX.pdf
path3 should point to the dockefiles.zip to execute Hadolint over
-t Can choose to test extractor, comparator, executor, or test all 3.
&emsp;To test extractor, docker-cis-v0Test.pdf and docker-cis-v1Test.pdf are needed in the extractor folder.
&emsp;To test executor, dockerfiles_test.zip is needed in the executor folder.
-s Skips the extractor phase since the Gemma phase can take extremely long to process. Only allowed if cis-r0-kdes.yaml and cis-r1-kdes.yaml are already present.
-m Can explicitly choose the maximum number of tokens Gemma can use for the output.
-b Can explicitly choose the batch size that is passed to Gemma for the number of prompts that are passed together to Gemma.
-z Can explicitly choose the number of docker files that are executed with Hadolint
-o Can explicitly choose the output file name where the CSV of the results go.
# REQUIRED
You will need to install the Docker Desktop application, Hadolint, and the packages found in requirements.txt. You will also need to have the Docker engine running and have a HuggingFace account to accept the agreements to have access to Gemma.
# Executable
You can also use the executable by downloading the executable: https://drive.google.com/file/d/17sTg0kKCKMs91gCE4er-dbr8Zr53Xojl/view?usp=sharing
Install `gdown`:
   ```bash
   pip install gdown
   ```
Download the file into the project directory:
   ```bash
   gdown 17sTg0kKCKMs91gCE4er-dbr8Zr53Xojl
   ```