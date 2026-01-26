## **DAY 6: File Handling**

### **THEORY SECTION**

#### **1\. Introduction to File Handling**

**Theory:**  
File handling allows programs to store data permanently and retrieve it later. Files are essential for data persistence, configuration, logging, and data exchange.

**Why File Handling?**  
\- **Persistence:** Data survives after program ends  
\- **Data Exchange:** Share data between programs  
\- **Backup:** Store important information  
\- **Logging:** Track program activity  
\- **Configuration:** Store settings

**Types of Files:**

1\. **Text Files (.txt, .csv, .json, etc.)**  
   \- Human-readable  
   \- Stores data as characters  
   \- Can be opened in text editors  
   \- Examples: logs, config files, data files

2\. **Binary Files** (.pdf, .jpg, .exe, etc.)  
   \- Machine-readable  
   \- Stores data as bytes  
   \- More compact and efficient  
   \- Examples: images, videos, executables

**File Operations:**  
1\. Open: Access file for reading/writing  
2\. Read: Retrieve data from file  
3\. Write: Store data in file  
4\. Close: Release file resource

\---

#### **2\. Opening and Closing Files**

**Theory:**  
Before working with a file, you must open it. After finishing, you should close it to free resources.

Opening Files \- open() Function:

Syntax:  
\`\`\`python  
file\_object \= open(filename, mode)  
\`\`\`

Parameters:  
\- filename: Path to file (string)  
\- mode: How to open file (string)

File Modes:

Text Modes:  
\- \`'r'\` \- Read (default) \- Error if file doesn't exist  
\- \`'w'\` \- Write \- Creates new or overwrites existing  
\- \`'a'\` \- Append \- Creates new or adds to existing  
\- \`'x'\` \- Exclusive creation \- Error if file exists

Binary Modes:  
\- \`'rb'\` \- Read binary  
\- \`'wb'\` \- Write binary  
\- \`'ab'\` \- Append binary

Combined Modes:  
\- \`'r+'\` \- Read and write  
\- \`'w+'\` \- Write and read (overwrites)  
\- \`'a+'\` \- Append and read

Closing Files:  
\`\`\`python  
file.close()  
\`\`\`

Why Close Files?  
\- Frees system resources  
\- Ensures data is written (flushes buffer)  
\- Prevents file corruption  
\- Good programming practice

Problem with Manual Closing:  
If error occurs before close(), file remains open.

Solution \- Context Manager (with statement):  
\`\`\`python  
with open(filename, mode) as file:  
    \# Work with file  
\# Automatically closed after block  
\`\`\`

Advantages of Context Manager:  
\- Automatic closing (even if exception occurs)  
\- Cleaner code  
\- Resource management guaranteed  
\- Preferred Pythonic way

\---

#### 3. Reading from Files 

Theory:  
Python provides several methods to read file content.

Reading Methods:

1. read() \- Read Entire File:  
\`\`\`python  
content \= file.read()  
\`\`\`  
\- Returns entire file as string  
\- File pointer moves to end  
\- Memory intensive for large files

2. read(size) \- Read Specific Bytes:  
\`\`\`python  
content \= file.read(100)  \# Read first 100 characters  
\`\`\`  
\- Returns specified number of characters  
\- Useful for large files

3. readline() \- Read Single Line:  
\`\`\`python  
line \= file.readline()  
\`\`\`  
\- Reads one line (including newline character)  
\- Returns empty string at end of file  
\- File pointer moves to next line

4. readlines() \- Read All Lines:  
\`\`\`python  
lines \= file.readlines()  
\`\`\`  
\- Returns list of all lines  
\- Each line is a list element  
\- Includes newline characters

5. Iterating Over File:  
\`\`\`python  
for line in file:  
    process(line)  
\`\`\`  
\- Memory efficient  
\- Reads one line at a time  
\- Preferred for large files

File Pointer Position:  
\- Keeps track of current position in file  
\- Methods like read() and readline() move it  
\- Use \`seek()\` to move manually  
\- Use \`tell()\` to get current position

Handling Newlines:  
\- Lines end with \`\\n\` (Unix/Mac) or \`\\r\\n\` (Windows)  
\- Use \`.strip()\` to remove whitespace  
\- Use \`.rstrip()\` to remove only trailing whitespace

\---

#### 4. Writing to Files 

Theory:  
Writing stores data from your program into files.

Writing Methods:

1. write() \- Write String:  
\`\`\`python  
file.write("Hello, World\!")  
\`\`\`  
\- Writes string to file  
\- Doesn't add newline automatically  
\- Returns number of characters written

2. writelines() \- Write List of Strings:  
\`\`\`python  
lines \= \["Line 1\\n", "Line 2\\n", "Line 3\\n"\]  
file.writelines(lines)  
\`\`\`  
\- Writes list of strings  
\- Doesn't add newlines automatically  
\- Must include \`\\n\` in strings

Write Modes Behavior:

'w' mode (Write):  
\- Creates new file if doesn't exist  
\- OVERWRITES existing file completely  
\- Dangerous \- all previous content lost

'a' mode (Append):  
\- Creates new file if doesn't exist  
\- Adds to end of existing file  
\- Preserves previous content  
\- Safer for adding data

'x' mode (Exclusive):  
\- Creates new file  
\- Raises error if file exists  
\- Prevents accidental overwriting

Best Practices:  
\- Always use context manager  
\- Check file exists before overwriting  
\- Use append mode when adding data  
\- Add newlines explicitly when needed  
\- Handle encoding (specify \`encoding='utf-8'\`)

\---

#### 5. File Positions and Seeking 

Theory:  
File objects maintain a position pointer. You can control where to read/write.

tell() Method:  
Returns current position (bytes from start).  
\`\`\`python  
position \= file.tell()  
\`\`\`

seek() Method:  
Moves file pointer to specific position.

Syntax:  
\`\`\`python  
file.seek(offset, whence)  
\`\`\`

Parameters:  
\- offset: Number of bytes to move  
\- whence: Reference point  
  \- \`0\` \- Beginning of file (default)  
  \- \`1\` \- Current position  
  \- \`2\` \- End of file

Examples:  
\`\`\`python  
file.seek(0)       \# Go to beginning  
file.seek(10)      \# Go to 10th byte  
file.seek(-5, 2\)   \# Go 5 bytes before end  
file.seek(5, 1\)    \# Move 5 bytes forward from current  
\`\`\`

Use Cases:  
\- Re-read file from beginning  
\- Skip to specific section  
\- Read file in chunks  
\- Random access in large files

\---

#### 6. Working with CSV Files 

Theory:  
CSV (Comma-Separated Values) is a common format for tabular data. Python's \`csv\` module provides tools to work with CSV files.

Why CSV?  
\- Human-readable  
\- Universal support (Excel, databases, etc.)  
\- Simple structure  
\- Easy to parse

CSV Module:  
\`\`\`python  
import csv  
\`\`\`

Reading CSV Files:

Method 1: csv.reader()  
\`\`\`python  
import csv

with open('data.csv', 'r') as file:  
    reader \= csv.reader(file)  
    for row in reader:  
        print(row)  \# row is a list  
\`\`\`

Method 2: csv.DictReader()  
\`\`\`python  
with open('data.csv', 'r') as file:  
    reader \= csv.DictReader(file)  
    for row in reader:  
        print(row)  \# row is a dictionary  
\`\`\`

Writing CSV Files:

Method 1: csv.writer()  
\`\`\`python  
import csv

data \= \[  
    \['Name', 'Age', 'City'\],  
    \['Alice', 25, 'New York'\],  
    \['Bob', 30, 'London'\]  
\]

with open('output.csv', 'w', newline='') as file:  
    writer \= csv.writer(file)  
    writer.writerows(data)  
\`\`\`

Method 2: csv.DictWriter()  
\`\`\`python  
data \= \[  
    {'Name': 'Alice', 'Age': 25},  
    {'Name': 'Bob', 'Age': 30}  
\]

with open('output.csv', 'w', newline='') as file:  
    fieldnames \= \['Name', 'Age'\]  
    writer \= csv.DictWriter(file, fieldnames=fieldnames)  
      
    writer.writeheader()  
    writer.writerows(data)  
\`\`\`

CSV Dialects:  
Different CSV formats (different delimiters, quote characters).

Custom Delimiter:  
\`\`\`python  
reader \= csv.reader(file, delimiter=';')  
writer \= csv.writer(file, delimiter='\\t')  
\`\`\`

\---

#### 7. Working with JSON Files 

Theory:  
JSON (JavaScript Object Notation) is a lightweight data format, perfect for configuration files and data exchange. Python's \`json\` module handles JSON data.

Why JSON?  
\- Human-readable and machine-parseable  
\- Native support in many languages  
\- Preserves data types (unlike CSV)  
\- Hierarchical structure support  
\- Web API standard

JSON Module:  
\`\`\`python  
import json  
\`\`\`

Python ↔ JSON Type Mapping:  
| Python | JSON |  
|--------|------|  
| dict | object |  
| list, tuple | array |  
| str | string |  
| int, float | number |  
| True | true |  
| False | false |  
| None | null |

Reading JSON Files:

Method 1: json.load() \- From File:  
\`\`\`python  
with open('data.json', 'r') as file:  
    data \= json.load(file)  
\`\`\`

Method 2: json.loads() \- From String:  
\`\`\`python  
json\_string \= '{"name": "Alice", "age": 25}'  
data \= json.loads(json\_string)  
\`\`\`

Writing JSON Files:

Method 1: json.dump() \- To File:  
\`\`\`python  
data \= {"name": "Alice", "age": 25, "city": "NYC"}

with open('data.json', 'w') as file:  
    json.dump(data, file, indent=4)  
\`\`\`

Method 2: json.dumps() \- To String:  
\`\`\`python  
json\_string \= json.dumps(data, indent=2)  
\`\`\`

Formatting Options:  
\- \`indent\` \- Pretty print with indentation  
\- \`sort\_keys\` \- Sort dictionary keys  
\- \`ensure\_ascii\` \- Escape non-ASCII characters

Example:  
\`\`\`python  
json.dump(data, file, indent=4, sort\_keys=True)  
\`\`\`

\---

#### 8. File and Directory Operations 

Theory:  
The \`os\` and \`pathlib\` modules provide tools for file system operations.

OS Module:  
\`\`\`python  
import os  
\`\`\`

Common Operations:

Check if File Exists:  
\`\`\`python  
os.path.exists('file.txt')  
\`\`\`

Check if Path is File:  
\`\`\`python  
os.path.isfile('file.txt')  
\`\`\`

Check if Path is Directory:  
\`\`\`python  
os.path.isdir('folder')  
\`\`\`

Get File Size:  
\`\`\`python  
os.path.getsize('file.txt')  \# bytes  
\`\`\`

Get Current Working Directory:  
\`\`\`python  
os.getcwd()  
\`\`\`

Change Directory:  
\`\`\`python  
os.chdir('/path/to/directory')  
\`\`\`

List Directory Contents:  
\`\`\`python  
os.listdir('.')  \# Current directory  
\`\`\`

Create Directory:  
\`\`\`python  
os.mkdir('new\_folder')  
os.makedirs('parent/child/folder')  \# Create nested directories  
\`\`\`

Remove File:  
\`\`\`python  
os.remove('file.txt')  
\`\`\`

Remove Directory:  
\`\`\`python  
os.rmdir('empty\_folder')  \# Only empty directories  
\`\`\`

Rename File:  
\`\`\`python  
os.rename('old.txt', 'new.txt')  
\`\`\`

Join Paths:  
\`\`\`python  
path \= os.path.join('folder', 'subfolder', 'file.txt')  
\`\`\`

Pathlib Module (Modern Approach):  
\`\`\`python  
from pathlib import Path  
\`\`\`

Advantages:  
\- Object-oriented  
\- More intuitive  
\- Cross-platform  
\- Cleaner syntax

Examples:  
\`\`\`python  
\# Create Path object  
p \= Path('data/file.txt')

\# Check existence  
p.exists()

\# Read file  
content \= p.read\_text()

\# Write file  
p.write\_text('Hello')

\# Get parts  
p.name        \# 'file.txt'  
p.stem        \# 'file'  
p.suffix      \# '.txt'  
p.parent      \# Path('data')

\# List directory  
for item in Path('.').iterdir():  
    print(item)  
\`\`\`

\---

### QUESTIONS & ANSWERS \- DAY 6

Q1: What's the difference between 'w' and 'a' mode?  
A:   
\- \`'w'\` (write) creates a new file or overwrites existing file completely  
\- \`'a'\` (append) creates a new file or adds to end of existing file  
\`\`\`python  
\# 'w' mode \- overwrites  
with open('file.txt', 'w') as f:  
    f.write('New content')  \# Old content lost

\# 'a' mode \- appends  
with open('file.txt', 'a') as f:  
    f.write('Additional content')  \# Old content preserved  
\`\`\`

Q2: Why use context manager (with statement) for files?  
A: Context manager automatically closes the file even if an exception occurs, preventing resource leaks and ensuring data is properly written.

Q3: What's the difference between read() and readline()?  
A:  
\- \`read()\`: Reads entire file as one string  
\- \`readline()\`: Reads one line at a time  
\`\`\`python  
\# read()  
content \= file.read()  \# "Line1\\nLine2\\nLine3"

\# readline()  
line1 \= file.readline()  \# "Line1\\n"  
line2 \= file.readline()  \# "Line2\\n"  
\`\`\`

Q4: How do you remove the newline character when reading lines?  
A: Use \`.strip()\` or \`.rstrip()\`:  
\`\`\`python  
line \= file.readline().strip()  \# Removes '\\n'  
\`\`\`

Q5: What happens if you try to read a file that doesn't exist?  
A: Python raises \`FileNotFoundError\`. Always use try-except or check existence first:  
\`\`\`python  
try:  
    with open('file.txt', 'r') as f:  
        content \= f.read()  
except FileNotFoundError:  
    print("File not found\!")  
\`\`\`

Q6: Can you read and write to the same file simultaneously?  
A: Yes, using \`'r+'\` mode, but be careful with file pointer position:  
\`\`\`python  
with open('file.txt', 'r+') as f:  
    content \= f.read()  
    f.write('New line')  \# Appends at end  
\`\`\`

Q7: What's the difference between json.load() and json.loads()?  
A:  
\- \`json.load()\`: Reads from file object  
\- \`json.loads()\`: Reads from string  
\`\`\`python  
\# load() \- from file  
with open('data.json') as f:  
    data \= json.load(f)

\# loads() \- from string  
data \= json.loads('{"name": "Alice"}')  
\`\`\`

Q8: How do you handle file encoding issues?  
A: Specify encoding explicitly:  
\`\`\`python  
with open('file.txt', 'r', encoding='utf-8') as f:  
    content \= f.read()  
\`\`\`

Q9: What's the difference between os.path and pathlib?  
A:  
\- \`os.path\`: Older, function-based approach  
\- \`pathlib\`: Modern, object-oriented approach (preferred)  
\`\`\`python  
\# os.path  
import os  
path \= os.path.join('folder', 'file.txt')  
exists \= os.path.exists(path)

\# pathlib  
from pathlib import Path  
path \= Path('folder') / 'file.txt'  
exists \= path.exists()  
\`\`\`

Q10: How do you read a file line by line efficiently for large files?  
A: Iterate directly over the file object:  
\`\`\`python  
with open('large\_file.txt', 'r') as f:  
    for line in f:  \# Memory efficient  
        process(line)  
\`\`\`

\---

### PRACTICAL EXAMPLES \- DAY 6

#### Practical 1: Basic File Reading

\`\`\`python  
\# Example 1: Read Entire File  
print("=== Read Entire File \===")

\# First, create a sample file  
with open('sample.txt', 'w') as f:  
    f.write("Hello, World\!\\n")  
    f.write("This is line 2.\\n")  
    f.write("This is line 3.\\n")

\# Now read it  
with open('sample.txt', 'r') as file:  
    content \= file.read()  
    print(content)

\# Example 2: Read Line by Line  
print("\\n=== Read Line by Line \===")

with open('sample.txt', 'r') as file:  
    line1 \= file.readline()  
    line2 \= file.readline()  
    line3 \= file.readline()  
      
    print(f"Line 1: {line1.strip()}")  
    print(f"Line 2: {line2.strip()}")  
    print(f"Line 3: {line3.strip()}")

\# Example 3: Read All Lines as List  
print("\\n=== Read All Lines \===")

with open('sample.txt', 'r') as file:  
    lines \= file.readlines()  
    print(f"Total lines: {len(lines)}")  
    for i, line in enumerate(lines, 1):  
        print(f"{i}: {line.strip()}")

\# Example 4: Iterate Over File  
print("\\n=== Iterate Over File \===")

with open('sample.txt', 'r') as file:  
    for line\_num, line in enumerate(file, 1):  
        print(f"Line {line\_num}: {line.strip()}")

\# Example 5: Read Specific Number of Characters  
print("\\n=== Read Specific Characters \===")

with open('sample.txt', 'r') as file:  
    first\_10 \= file.read(10)  
    print(f"First 10 characters: '{first\_10}'")  
      
    next\_10 \= file.read(10)  
    print(f"Next 10 characters: '{next\_10}'")

\# Example 6: File with Exception Handling  
print("\\n=== Safe File Reading \===")

def read\_file\_safe(filename):  
    try:  
        with open(filename, 'r') as file:  
            return file.read()  
    except FileNotFoundError:  
        return f"Error: File '{filename}' not found"  
    except PermissionError:  
        return f"Error: No permission to read '{filename}'"

print(read\_file\_safe('sample.txt'))  
print(read\_file\_safe('nonexistent.txt'))  
\`\`\`

\---

#### Practical 2: File Writing

\`\`\`python  
\# Example 1: Basic Write  
print("=== Write to File \===")

with open('output.txt', 'w') as file:  
    file.write("Hello, File\!\\n")  
    file.write("This is a new file.\\n")  
    file.write("Written by Python.\\n")

print("File written successfully")

\# Read back to verify  
with open('output.txt', 'r') as file:  
    print(file.read())

\# Example 2: Write Multiple Lines  
print("\\n=== Write Multiple Lines \===")

lines \= \[  
    "Line 1: Introduction\\n",  
    "Line 2: Body\\n",  
    "Line 3: Conclusion\\n"  
\]

with open('multi\_line.txt', 'w') as file:  
    file.writelines(lines)

\# Verify  
with open('multi\_line.txt', 'r') as file:  
    print(file.read())

\# Example 3: Append Mode  
print("\\n=== Append to File \===")

\# Create initial file  
with open('log.txt', 'w') as file:  
    file.write("Log started\\n")

\# Append to it  
with open('log.txt', 'a') as file:  
    file.write("Entry 1: User logged in\\n")  
    file.write("Entry 2: Data processed\\n")  
    file.write("Entry 3: User logged out\\n")

\# Show final content  
with open('log.txt', 'r') as file:  
    print(file.read())

\# Example 4: Write with Formatting  
print("\\n=== Formatted Writing \===")

students \= \[  
    {"name": "Alice", "score": 85},  
    {"name": "Bob", "score": 92},  
    {"name": "Carol", "score": 78}  
\]

with open('grades.txt', 'w') as file:  
    file.write("Student Grade Report\\n")  
    file.write("=" \* 40 \+ "\\n")  
      
    for student in students:  
        line \= f"{student\['name'\]:15} {student\['score'\]:\>3}\\n"  
        file.write(line)  
      
    file.write("=" \* 40 \+ "\\n")

\# Display  
with open('grades.txt', 'r') as file:  
    print(file.read())

\# Example 5: Overwrite Warning  
print("\\n=== Overwrite Demonstration \===")

\# Create file  
with open('demo.txt', 'w') as file:  
    file.write("Original content\\n")

print("Original content:")  
with open('demo.txt', 'r') as file:  
    print(file.read())

\# Overwrite (be careful\!)  
with open('demo.txt', 'w') as file:  
    file.write("New content (original lost\!)\\n")

print("After overwrite:")  
with open('demo.txt', 'r') as file:  
    print(file.read())

\# Example 6: Exclusive Creation  
print("\\n=== Exclusive Creation \===")

try:  
    \# This will succeed (file doesn't exist yet)  
    with open('new\_file.txt', 'x') as file:  
        file.write("Created exclusively\\n")  
    print("File created successfully")  
except FileExistsError:  
    print("File already exists\!")

try:  
    \# This will fail (file now exists)  
    with open('new\_file.txt', 'x') as file:  
        file.write("This won't work\\n")  
except FileExistsError:  
    print("Cannot create \- file already exists\!")  
\`\`\`

\---

#### Practical 3: CSV File Operations

\`\`\`python  
import csv

\# Example 1: Writing CSV  
print("=== Write CSV File \===")

\# Student data  
students \= \[  
    \['Name', 'Age', 'Grade', 'City'\],  
    \['Alice', 20, 'A', 'Kathmandu'\],  
    \['Bob', 22, 'B', 'Pokhara'\],  
    \['Carol', 21, 'A', 'Lalitpur'\],  
    \['David', 23, 'C', 'Bhaktapur'\]  
\]

with open('students.csv', 'w', newline='') as file:  
    writer \= csv.writer(file)  
    writer.writerows(students)

print("CSV file created")

\# Example 2: Reading CSV with csv.reader  
print("\\n=== Read CSV with reader \===")

with open('students.csv', 'r') as file:  
    reader \= csv.reader(file)  
      
    for row in reader:  
        print(row)

\# Example 3: Reading CSV with DictReader  
print("\\n=== Read CSV with DictReader \===")

with open('students.csv', 'r') as file:  
    reader \= csv.DictReader(file)  
      
    for row in reader:  
        print(f"{row\['Name'\]} is {row\['Age'\]} years old, Grade: {row\['Grade'\]}")

\# Example 4: Writing CSV with DictWriter  
print("\\n=== Write CSV with DictWriter \===")

products \= \[  
    {'Product': 'Laptop', 'Price': 1200, 'Quantity': 5},  
    {'Product': 'Mouse', 'Price': 25, 'Quantity': 20},  
    {'Product': 'Keyboard', 'Price': 75, 'Quantity': 15}  
\]

with open('products.csv', 'w', newline='') as file:  
    fieldnames \= \['Product', 'Price', 'Quantity'\]  
    writer \= csv.DictWriter(file, fieldnames=fieldnames)  
      
    writer.writeheader()  
    writer.writerows(products)

print("Products CSV created")

\# Read it back  
with open('products.csv', 'r') as file:  
    reader \= csv.DictReader(file)  
    for row in reader:  
        total \= int(row\['Price'\]) \* int(row\['Quantity'\])  
        print(f"{row\['Product'\]}: ${total}")

\# Example 5: Custom Delimiter  
print("\\n=== Custom Delimiter (TSV) \===")

data \= \[

    \['Name', 'Score', 'Status

Continue

12:39 PM

'\], \['Alice', '95', 'Pass'\], \['Bob', '87', 'Pass'\], \['Carol', '55', 'Fail'\] \]

# Write with tab delimiter

with open('data.tsv', 'w', newline='') as file: writer \= csv.writer(file, delimiter='\\t') writer.writerows(data)

# Read it back

print("Tab-separated data:") with open('data.tsv', 'r') as file: reader \= csv.reader(file, delimiter='\\t') for row in reader: print(row)

# Example 6: CSV Data Processing

print("\\n=== Process CSV Data \===")

# Calculate statistics from students.csv

with open('students.csv', 'r') as file: reader \= csv.DictReader(file)

ages \= \[\]  
grade\_count \= {'A': 0, 'B': 0, 'C': 0}

for row in reader:  
    ages.append(int(row\['Age'\]))  
    grade\_count\[row\['Grade'\]\] \+= 1

avg\_age \= sum(ages) / len(ages)

print(f"Average age: {avg\_age:.1f}")

print(f"Grade distribution: {grade\_count}")

\---

#### Practical 4: JSON File Operations

\`\`\`python  
import json

\# Example 1: Write JSON  
print("=== Write JSON File \===")

student \= {  
    "name": "Alice Johnson",  
    "age": 20,  
    "major": "Data Science",  
    "gpa": 3.8,  
    "courses": \["Python", "Statistics", "Machine Learning"\],  
    "address": {  
        "city": "Kathmandu",  
        "country": "Nepal"  
    }  
}

with open('student.json', 'w') as file:  
    json.dump(student, file, indent=4)

print("JSON file created")

\# Example 2: Read JSON  
print("\\n=== Read JSON File \===")

with open('student.json', 'r') as file:  
    data \= json.load(file)  
      
    print(f"Name: {data\['name'\]}")  
    print(f"Major: {data\['major'\]}")  
    print(f"Courses: {', '.join(data\['courses'\])}")  
    print(f"Location: {data\['address'\]\['city'\]}, {data\['address'\]\['country'\]}")

\# Example 3: JSON with List  
print("\\n=== JSON Array \===")

students \= \[  
    {"name": "Alice", "score": 85},  
    {"name": "Bob", "score": 92},  
    {"name": "Carol", "score": 78}  
\]

with open('students.json', 'w') as file:  
    json.dump(students, file, indent=2)

\# Read and process  
with open('students.json', 'r') as file:  
    data \= json.load(file)  
      
    print("Student Scores:")  
    for student in data:  
        print(f"  {student\['name'\]}: {student\['score'\]}")

\# Example 4: JSON String Operations  
print("\\n=== JSON String Conversion \===")

person \= {"name": "John", "age": 30, "city": "NYC"}

\# Convert to JSON string  
json\_string \= json.dumps(person, indent=2)  
print("JSON String:")  
print(json\_string)

\# Parse JSON string  
parsed \= json.loads(json\_string)  
print(f"\\nParsed: {parsed}")

\# Example 5: Pretty Printing Options  
print("\\n=== JSON Formatting Options \===")

data \= {  
    "z\_last": "value",  
    "a\_first": "value",  
    "nested": {"b": 2, "a": 1}  
}

\# With sorting  
print("Sorted keys:")  
print(json.dumps(data, indent=2, sort\_keys=True))

\# Example 6: Complex JSON Structure  
print("\\n=== Complex JSON Structure \===")

course\_data \= {  
    "course": "Data Science with Python",  
    "duration": "8 weeks",  
    "students": \[  
        {  
            "id": 1,  
            "name": "Alice",  
            "grades": {  
                "midterm": 85,  
                "final": 90,  
                "project": 92  
            }  
        },  
        {  
            "id": 2,  
            "name": "Bob",  
            "grades": {  
                "midterm": 78,  
                "final": 82,  
                "project": 85  
            }  
        }  
    \]  
}

with open('course.json', 'w') as file:  
    json.dump(course\_data, file, indent=4)

\# Read and calculate averages  
with open('course.json', 'r') as file:  
    data \= json.load(file)  
      
    print(f"Course: {data\['course'\]}")  
    print(f"Duration: {data\['duration'\]}")  
    print("\\nStudent Averages:")  
      
    for student in data\['students'\]:  
        grades \= student\['grades'\]  
        avg \= sum(grades.values()) / len(grades)  
        print(f"  {student\['name'\]}: {avg:.2f}")  
\`\`\`

\---

#### Practical 5: File System Operations

\`\`\`python  
import os  
from pathlib import Path

\# Example 1: Check File Existence  
print("=== Check File Existence \===")

files\_to\_check \= \['sample.txt', 'nonexistent.txt', 'output.txt'\]

for filename in files\_to\_check:  
    if os.path.exists(filename):  
        print(f"✓ {filename} exists")  
    else:  
        print(f"✗ {filename} does not exist")

\# Example 2: File Information  
print("\\n=== File Information \===")

filename \= 'sample.txt'  
if os.path.exists(filename):  
    size \= os.path.getsize(filename)  
    is\_file \= os.path.isfile(filename)  
    is\_dir \= os.path.isdir(filename)  
      
    print(f"File: {filename}")  
    print(f"Size: {size} bytes")  
    print(f"Is file: {is\_file}")  
    print(f"Is directory: {is\_dir}")

\# Example 3: Directory Operations  
print("\\n=== Directory Operations \===")

\# Create directory  
if not os.path.exists('test\_folder'):  
    os.mkdir('test\_folder')  
    print("Created: test\_folder")

\# Create nested directories  
if not os.path.exists('parent/child/grandchild'):  
    os.makedirs('parent/child/grandchild')  
    print("Created: parent/child/grandchild")

\# List directory contents  
print("\\nCurrent directory contents:")  
for item in os.listdir('.'):  
    item\_type \= "DIR" if os.path.isdir(item) else "FILE"  
    print(f"  \[{item\_type}\] {item}")

\# Example 4: Path Manipulation  
print("\\n=== Path Manipulation \===")

\# Join paths (cross-platform)  
file\_path \= os.path.join('folder', 'subfolder', 'file.txt')  
print(f"Joined path: {file\_path}")

\# Get current directory  
current\_dir \= os.getcwd()  
print(f"Current directory: {current\_dir}")

\# Get absolute path  
abs\_path \= os.path.abspath('sample.txt')  
print(f"Absolute path: {abs\_path}")

\# Example 5: Using Pathlib (Modern Approach)  
print("\\n=== Pathlib Examples \===")

\# Create Path object  
p \= Path('sample.txt')

print(f"Exists: {p.exists()}")  
print(f"Is file: {p.is\_file()}")  
print(f"Name: {p.name}")  
print(f"Suffix: {p.suffix}")  
print(f"Stem: {p.stem}")

\# Read/Write with pathlib  
p\_new \= Path('pathlib\_test.txt')  
p\_new.write\_text("Hello from pathlib\!\\n")  
content \= p\_new.read\_text()  
print(f"Content: {content.strip()}")

\# Example 6: Iterate Directory with Pathlib  
print("\\n=== Iterate Directory \===")

print("All .txt files:")  
for txt\_file in Path('.').glob('\*.txt'):  
    print(f"  {txt\_file.name} ({txt\_file.stat().st\_size} bytes)")

\# Example 7: File Operations  
print("\\n=== Rename and Copy \===")

\# Create test file  
test\_file \= Path('rename\_test.txt')  
test\_file.write\_text("Test content")

\# Rename  
new\_name \= Path('renamed\_file.txt')  
if not new\_name.exists():  
    test\_file.rename(new\_name)  
    print(f"Renamed: {test\_file.name} → {new\_name.name}")

\# Cleanup function  
def cleanup\_demo\_files():  
    """Remove demo files created during examples"""  
    demo\_files \= \[  
        'sample.txt', 'output.txt', 'multi\_line.txt', 'log.txt',  
        'grades.txt', 'demo.txt', 'new\_file.txt', 'students.csv',  
        'products.csv', 'data.tsv', 'student.json', 'students.json',  
        'course.json', 'pathlib\_test.txt', 'renamed\_file.txt'  
    \]  
      
    for file in demo\_files:  
        try:  
            if os.path.exists(file):  
                os.remove(file)  
        except:  
            pass  
      
    \# Remove directories  
    try:  
        if os.path.exists('test\_folder'):  
            os.rmdir('test\_folder')  
        if os.path.exists('parent'):  
            os.rmdir('parent/child/grandchild')  
            os.rmdir('parent/child')  
            os.rmdir('parent')  
    except:  
        pass

\# Uncomment to cleanup  
\# cleanup\_demo\_files()  
\`\`\`

\---

### HANDS-ON LAB EXERCISES \- DAY 6

Exercise 1: Log File Analyzer  
\`\`\`python  
"""  
Create a log file analyzer:  
1\. Read a log file (create sample log first)  
2\. Count total lines  
3\. Count error lines (containing "ERROR")  
4\. Count warning lines (containing "WARNING")  
5\. Extract timestamps  
6\. Write summary to new file

Sample log format:  
2024-01-20 10:30:15 INFO User logged in  
2024-01-20 10:31:22 ERROR Database connection failed  
2024-01-20 10:32:10 WARNING Low disk space  
"""

\# Your code here  
\`\`\`

Exercise 2: Student Grade Manager (CSV)  
\`\`\`python  
"""  
Create a student grade management system using CSV:

Features:  
1\. Add new student (name, id, scores for 3 subjects)  
2\. Read all students  
3\. Calculate average for each student  
4\. Find highest scorer  
5\. Update student scores  
6\. Generate report card (write to new CSV)

CSV format: ID, Name, Math, Science, English  
"""

\# Your code here  
\`\`\`

Exercise 3: Configuration Manager (JSON)  
\`\`\`python  
"""  
Create an application configuration manager:

Features:  
1\. Load config from JSON file  
2\. Update specific settings  
3\. Save config back to file  
4\. Validate config values  
5\. Reset to default settings  
6\. Export config summary to text file

Config structure:  
{  
    "app\_name": "MyApp",  
    "version": "1.0",  
    "settings": {  
        "theme": "dark",  
        "language": "en",  
        "notifications": true  
    },  
    "database": {  
        "host": "localhost",  
        "port": 5432  
    }  
}  
"""

\# Your code here  
\`\`\`

Exercise 4: File Backup Utility  
\`\`\`python  
"""  
Create a simple file backup utility:

Features:  
1\. List all .txt files in current directory  
2\. Create 'backups' folder if doesn't exist  
3\. Copy each .txt file to backups with timestamp  
4\. Log all operations to backup\_log.txt  
5\. Handle errors gracefully  
6\. Display summary of backed up files

Bonus: Add option to backup specific file types  
"""

\# Your code here  
\`\`\`

Exercise 5: Contact Book Application  
\`\`\`python  
"""  
Create a contact book using JSON:

Features:  
1\. Add contact (name, phone, email, address)  
2\. View all contacts  
3\. Search contact by name  
4\. Update contact  
5\. Delete contact  
6\. Export contacts to CSV  
7\. Import contacts from CSV  
8\. Save/Load from JSON file

Use proper file handling and exception handling  
"""

\# Your code here  
\`\`\`

\---

