import os

def test_output_exists():
    assert os.path.exists("output.txt")

def test_sorted():
    with open("output.txt") as f:
        nums = [int(x.strip()) for x in f.readlines()]
    assert nums == sorted(nums)

def test_no_duplicates():
    with open("output.txt") as f:
        nums = [int(x.strip()) for x in f.readlines()]
    assert len(nums) == len(set(nums))

def test_integers():
    with open("output.txt") as f:
        for line in f:
            assert line.strip().isdigit()
