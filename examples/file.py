from pathlib import Path

# Read complete text from a file
example_path = Path(__file__).with_name("example.txt")
with open(example_path, "r") as file:
    text = file.read()
    print(f"Read {len(text)} characters from example.txt")
    print(text)

print("\n" + "="*50 + "\n")
# Read text from a file line by line
with open(example_path, "r") as file:
    lines = file.readlines()
    print(f"Read {len(lines)} lines from example.txt")
    for line in lines:
        print(line.strip())

# Read text from file using streaming (generator)
def read_file_streaming(file_path):
    with open(file_path, "r") as file:
        for line in file:
            yield line.strip()      

reading_stream = read_file_streaming(example_path)
print("\n" + "="*50 + "\n")
print("Reading file using streaming:")
for line in reading_stream:
    print(line)


# Read and write line by line using streaming
output_path = Path(__file__).with_name("output.txt")
with open(example_path, "r") as input_file, open(output_path, "w") as output_file:
    for line in input_file:
        output_file.write(line)
print(f"\nWritten content to {output_path}")