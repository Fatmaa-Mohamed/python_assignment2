class FileProcessor:
    def __init__(self, filename):
        self.filename = filename

    def read_file_lines(self):
        """Read lines from file and yield one by one"""
        with open(self.filename, 'r', encoding='utf-8') as f:
            for line in f:
                yield line

    def filter_lines(self, lines, keyword):
        """Yield lines containing a searched keyword"""
        for line in lines:
            if keyword in line:
                yield line

    def strip_lines(self, lines):
        """Yield lines without spaces"""
        for line in lines:
            yield line.strip()

    def number_lines(self, lines):
        """Yield numbered lines"""
        for i, line in enumerate(lines, start =1):
            yield f"{i} {line}"

    def chunk_lines(self, lines, chunk_size: int):
        """Yield chunks of lines for a given size"""
        chunk = []
        for line in lines:
            chunk.append(line)
            if len(chunk) == chunk_size:
                yield chunk
                chunk = []
        if chunk:
            yield chunk

    def reverse_lines(self):
        """Yield reversed line order"""
        with open(self.filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in reversed(lines):
                yield line


if __name__ == "__main__":
    sample_text = """Hello World
Python Programming
This is a test
Python is awesome
Final line"""
    with open("sample.txt", "w", encoding="utf-8") as f:
        f.write(sample_text)

    processor = FileProcessor("sample.txt")

    print("All lines:")
    for line in processor.read_file_lines():
        print(repr(line))

    print("\nFiltered (Python):")
    lines = processor.read_file_lines()
    for line in processor.strip_lines(processor.filter_lines(lines, "Python")):
        print(line)

    print("\nNumbered Lines:")
    lines = processor.read_file_lines()
    for line in processor.number_lines(processor.strip_lines(lines)):
        print(line)

    print("\nChunks of 2 lines:")
    lines = processor.read_file_lines()
    for chunk in processor.chunk_lines(lines, 2):
        print(chunk)

    print("\nReversed lines:")
    for line in processor.reverse_lines():
        print(line.strip())
        