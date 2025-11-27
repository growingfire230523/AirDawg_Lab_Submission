id: sample_list_ops
name: "List Processing CLI Task"
description: |
  You are given a text file called numbers.txt containing one integer per line.
  Your task:
    1. Read the numbers from the file
    2. Remove duplicates
    3. Sort them in ascending order
    4. Save the result to output.txt

  The final file MUST:
    - Contain one integer per line
    - Contain no duplicates
    - Be sorted ascending

resources:
  - numbers.txt

success_criteria:
  - output.txt exists
  - output.txt is sorted ascending
  - output.txt contains no duplicates
  - output.txt contains only integers

difficulty: easy
