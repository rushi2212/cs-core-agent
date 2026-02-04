from ..llm.ollama import ask_ollama
from ..llm.groq_api import ask_groq
import os


def chat_with_tutor(subject: str, question: str):
    """
    Tool that communicates with LLM
    """

    prompt = f"""
You are an expert computer science tutor specialized in {subject}. 

Student Question: {question}

Provide a clear, detailed explanation that:
- Directly answers the question with accurate technical information
- Uses simple language suitable for students
- Includes practical examples or analogies when helpful
- Breaks down complex topics step-by-step
- Provides code examples if relevant to the question
- Is encouraging and supportive in tone

Answer the question thoroughly and completely.
"""

    # Try Groq first with extended timeout
    if os.getenv("GROQ_API_KEY"):
        try:
            print(f"[DEBUG] Attempting Groq for: {question[:50]}...")
            response = ask_groq(prompt, timeout=30)
            if response:
                print(f"[DEBUG] Groq responded successfully")
                return response
        except Exception as e:
            print(f"[DEBUG] Groq failed: {str(e)[:100]}")

    # Try Ollama with extended timeout
    try:
        print(f"[DEBUG] Attempting Ollama with 30s timeout")
        response = ask_ollama(prompt, timeout=30)
        if response:
            print(f"[DEBUG] Ollama responded successfully")
            return response
    except Exception as e:
        print(f"[DEBUG] Ollama failed: {str(e)[:100]}")

    # Fallback mock responses with detailed content
    concepts_lower = question.lower()

    if "deadlock" in concepts_lower:
        return "A deadlock is a situation where two or more processes are permanently blocked, each waiting for resources held by the other. The four necessary conditions are: 1) Mutual Exclusion - resources can't be shared, 2) Hold and Wait - processes hold resources while waiting for more, 3) No Preemption - resources can't be forcibly taken, 4) Circular Wait - circular chain of processes waiting for resources. To prevent deadlocks, we can break any of these conditions through techniques like resource ordering, deadlock detection, or using timeouts."

    elif "normalization" in concepts_lower or "normal form" in concepts_lower:
        return "Database normalization is the process of organizing data to reduce redundancy and improve data integrity. The main normal forms are: 1NF (First Normal Form) - eliminate repeating groups and ensure atomic values, 2NF (Second Normal Form) - remove partial dependencies on composite keys, 3NF (Third Normal Form) - eliminate transitive dependencies, BCNF (Boyce-Codd Normal Form) - a stricter version of 3NF. Higher normalization reduces anomalies but may require more joins in queries."

    elif "inheritance" in concepts_lower:
        return "Inheritance is a fundamental OOP concept where a new class (child/derived class) is created based on an existing class (parent/base class). The child class inherits attributes and methods from the parent, promoting code reuse. Types include: Single Inheritance (one parent), Multiple Inheritance (multiple parents), Multilevel Inheritance (chain of inheritance), and Hierarchical Inheritance (multiple children from one parent). It supports the 'is-a' relationship in object-oriented design."

    elif "tcp" in concepts_lower or "transmission control" in concepts_lower:
        return "TCP (Transmission Control Protocol) is a connection-oriented protocol that provides reliable data transmission. Key features: 1) Connection establishment via 3-way handshake (SYN, SYN-ACK, ACK), 2) Flow control using sliding window, 3) Error detection and retransmission, 4) Ordered delivery of packets, 5) Congestion control. TCP is used when reliability is crucial (HTTP, FTP, email), while UDP is used when speed matters more (streaming, gaming)."

    elif "process" in concepts_lower and "thread" in concepts_lower:
        return """Process vs Thread:

A **Process** is an independent program in execution with its own memory space. Each process has:
- Separate memory address space
- Own system resources (files, I/O devices)
- Independent execution context
- Higher overhead for creation and context switching

A **Thread** is a lightweight unit of execution within a process. Threads share:
- Same memory address space as parent process
- Process resources
- Lower overhead for creation and switching
- Direct communication through shared memory

**Key Differences:**
1. Memory: Processes have separate memory, threads share memory
2. Communication: Inter-process communication (IPC) is complex, inter-thread communication is simple
3. Creation: Process creation is expensive, thread creation is cheaper
4. Isolation: Processes are isolated, threads are not
5. Crash impact: One process crash doesn't affect others, one thread crash can affect the whole process"""

    elif "polymorphism" in concepts_lower:
        return """Polymorphism means "many forms" - the ability of objects to take on multiple forms.

**Types:**

1. **Compile-time (Static) Polymorphism:**
   - Method Overloading: Same method name, different parameters
   - Operator Overloading: Redefining operators for custom types
   
   Example:
   ```python
   class Math:
       def add(self, a, b):
           return a + b
       def add(self, a, b, c):  # Overloaded
           return a + b + c
   ```

2. **Runtime (Dynamic) Polymorphism:**
   - Method Overriding: Child class redefines parent class method
   
   Example:
   ```python
   class Animal:
       def speak(self):
           pass
   
   class Dog(Animal):
       def speak(self):
           return "Woof!"
   
   class Cat(Animal):
       def speak(self):
           return "Meow!"
   ```

Benefits: Code reusability, flexibility, easier maintenance"""

    elif "index" in concepts_lower and ("database" in concepts_lower or "dbms" in concepts_lower):
        return """Database Indexing is a data structure technique to speed up data retrieval operations.

**How it works:**
- Creates a separate structure (usually B-Tree or Hash) pointing to actual data
- Like a book's index - helps locate information quickly without scanning everything

**Types:**
1. **Primary Index:** On primary key, automatically created
2. **Secondary Index:** On non-key columns
3. **Unique Index:** Ensures no duplicate values
4. **Composite Index:** On multiple columns
5. **Clustered Index:** Reorders physical data storage (only 1 per table)
6. **Non-clustered Index:** Separate structure with pointers

**Advantages:**
- Faster SELECT queries with WHERE, JOIN, ORDER BY
- Enforces uniqueness
- Improves query performance dramatically

**Disadvantages:**
- Slows down INSERT, UPDATE, DELETE operations
- Requires additional storage space
- Maintenance overhead

**When to use:**
- Columns frequently used in WHERE clauses
- Foreign key columns
- Columns used in JOIN operations
- Large tables with many read operations"""

    elif "osi" in concepts_lower or "layer" in concepts_lower and "network" in concepts_lower:
        return """OSI Model (Open Systems Interconnection) - 7 Layers:

**7. Application Layer:**
- User interface and application services
- Protocols: HTTP, FTP, SMTP, DNS
- End-user applications

**6. Presentation Layer:**
- Data translation, encryption, compression
- Format conversion (JPEG, ASCII, MPEG)
- Data representation

**5. Session Layer:**
- Establishes, manages, terminates sessions
- Dialog control and synchronization
- Authentication and authorization

**4. Transport Layer:**
- End-to-end communication and reliability
- Protocols: TCP (reliable), UDP (fast)
- Segmentation, flow control, error recovery

**3. Network Layer:**
- Routing and forwarding packets
- Protocols: IP, ICMP, ARP
- Logical addressing (IP addresses)

**2. Data Link Layer:**
- Node-to-node data transfer
- MAC addressing, error detection
- Protocols: Ethernet, Wi-Fi (802.11)
- Divided into LLC and MAC sublayers

**1. Physical Layer:**
- Physical transmission of raw bits
- Cables, switches, voltage, radio frequencies
- Hardware specifications

**Mnemonic:** "All People Seem To Need Data Processing" """

    elif "er diagram" in concepts_lower or "entity relationship" in concepts_lower:
        return """ER Diagram (Entity-Relationship Diagram) is a visual representation of database structure showing entities and their relationships.

**Key Components:**

1. **Entity:** Real-world object or concept (represented as rectangles)
   - Strong Entity: Has its own primary key (e.g., Student, Course)
   - Weak Entity: Depends on another entity (double rectangle)

2. **Attributes:** Properties of entities (represented as ovals)
   - Simple: Cannot be divided (e.g., age, name)
   - Composite: Can be divided (e.g., address → street, city, zip)
   - Derived: Calculated from other attributes (e.g., age from DOB)
   - Multi-valued: Can have multiple values (e.g., phone numbers)
   - Key Attribute: Uniquely identifies entity (underlined)

3. **Relationships:** Associations between entities (represented as diamonds)
   - One-to-One (1:1): Person ↔ Passport
   - One-to-Many (1:N): Department ↔ Employees
   - Many-to-Many (M:N): Students ↔ Courses

4. **Cardinality:** Number of instances in a relationship
   - Minimum cardinality: Minimum occurrences (0 or 1)
   - Maximum cardinality: Maximum occurrences (1 or many)

**Example:**
```
Student [StudentID, Name, Email]
    |
    | Enrolls (M:N)
    |
Course [CourseID, Title, Credits]
```

**Steps to Create ER Diagram:**
1. Identify all entities
2. Define attributes for each entity
3. Identify primary keys
4. Establish relationships between entities
5. Determine cardinality ratios
6. Identify weak entities and their dependencies

**Benefits:**
- Visual database design
- Easy communication with stakeholders
- Foundation for database schema
- Helps identify redundancy and anomalies"""

    # If no specific match, provide a more helpful generic response
    return f"""I apologize, but I'm currently experiencing connectivity issues with the AI service. However, I can still help!

For your question about **{subject}**, here are some suggestions:

1. **Be specific:** Include technical terms or concept names
2. **Ask about:** definitions, differences, advantages/disadvantages, examples
3. **Topics I can help with:**
   - OS: Processes, threads, deadlocks, scheduling, memory management
   - DBMS: Normalization, indexing, transactions, SQL queries
   - OOPS: Inheritance, polymorphism, encapsulation, abstraction
   - CN: OSI model, TCP/IP, protocols, routing

Please try rephrasing your question with specific concept names, and I'll do my best to help!

Your question: "{question}"
"""
