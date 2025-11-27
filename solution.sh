#!/bin/bash
set -e

sort -n numbers.txt | uniq > output.txt
