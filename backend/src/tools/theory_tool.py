from ..llm.ollama import ask_ollama
from ..llm.groq_api import ask_groq
import os


def generate_theory(subject: str, concept: str):
    """
    Generate comprehensive theory/explanation for a concept using AI
    """

    prompt = f"""
You are a computer science educator creating study material for students.

Generate a comprehensive yet easy-to-understand explanation for:
Subject: {subject}
Concept: {concept}

Structure your response with:
1. Introduction - What is this concept and why is it important?
2. Core Concepts - The main ideas and principles
3. How It Works - Detailed explanation with examples
4. Real-world Applications - Where and how it's used
5. Key Points to Remember - Important takeaways

Keep the language simple and include practical examples.
Make it engaging and informative for students learning this concept.
"""

    # Try Groq first, fallback to Ollama, then mock
    try:
        if os.getenv("GROQ_API_KEY"):
            response = ask_groq(prompt, timeout=5)
            if response:
                return response
    except Exception as e:
        print(f"Groq skipped in theory generation: {str(e)[:30]}")

    try:
        response = ask_ollama(prompt, timeout=5)
        if response and response != "No response generated.":
            return response
    except Exception as e:
        print(f"Ollama error in theory generation: {e}")

    # Fallback comprehensive theories
    theories = {
        "Deadlocks": """
**Introduction**
Deadlock is a situation in operating systems where two or more processes are permanently blocked, waiting for each other to release resources. It's a critical concept in concurrent programming and system design.

**Core Concepts - The Four Coffman Conditions**
For a deadlock to occur, all four conditions must be present simultaneously:
1. **Mutual Exclusion**: Resources cannot be shared; only one process can use a resource at a time
2. **Hold and Wait**: Processes hold allocated resources while waiting for additional resources
3. **No Preemption**: Resources cannot be forcibly taken from processes; they must be released voluntarily
4. **Circular Wait**: A circular chain of processes exists, where each process holds resources needed by the next

**How It Works**
Imagine two processes: P1 holds Resource A and needs Resource B, while P2 holds Resource B and needs Resource A. Neither can proceed, creating a deadlock.

**Prevention and Handling**
- **Prevention**: Break one of the four conditions
- **Avoidance**: Use algorithms like Banker's Algorithm
- **Detection**: Use Resource Allocation Graphs
- **Recovery**: Terminate processes or preempt resources

**Key Points to Remember**
- All four Coffman conditions must exist for deadlock
- Prevention is better than detection and recovery
- Real-world examples: database locks, network protocols
""",
        "Normalization": """
**Introduction**
Database normalization is the process of organizing data to minimize redundancy and dependency. It's essential for efficient database design and maintaining data integrity.

**Core Concepts - Normal Forms**
1. **1NF (First Normal Form)**: Eliminate repeating groups, ensure atomic values
2. **2NF (Second Normal Form)**: Remove partial dependencies on composite keys
3. **3NF (Third Normal Form)**: Eliminate transitive dependencies
4. **BCNF (Boyce-Codd Normal Form)**: Stricter version of 3NF

**How It Works**
Start with an unnormalized table containing redundant data. Apply normalization rules progressively:
- 1NF: Split multi-valued attributes into separate rows
- 2NF: Create separate tables for data that applies to multiple records
- 3NF: Remove columns that don't depend on the primary key

**Real-world Applications**
- E-commerce databases: Separate customer, order, and product tables
- Banking systems: Account, transaction, and customer information
- Social media: User profiles, posts, comments in different tables

**Key Points to Remember**
- Higher normalization reduces redundancy but may increase query complexity
- Denormalization is sometimes used for performance in read-heavy systems
- Balance between normalization and practical performance needs
""",
        "Inheritance": """
**Introduction**
Inheritance is a fundamental pillar of Object-Oriented Programming (OOP) that allows classes to inherit properties and methods from other classes, promoting code reuse.

**Core Concepts**
- **Parent/Base Class**: The class being inherited from
- **Child/Derived Class**: The class that inherits
- **Method Overriding**: Child class redefining parent methods
- **Super keyword**: Accessing parent class members

**Types of Inheritance**
1. **Single**: One child, one parent
2. **Multiple**: One child, multiple parents
3. **Multilevel**: Chain of inheritance (A→B→C)
4. **Hierarchical**: Multiple children from one parent

**How It Works**
Child classes inherit all methods and properties from parent classes and can add new ones or override existing ones.

**Real-world Applications**
- GUI frameworks: Button, TextField inherit from Component
- Game development: Player, Enemy inherit from Character
- Business applications: Employee types inherit from Employee base

**Key Points to Remember**
- Represents "is-a" relationship
- Promotes code reusability and maintainability
- Can lead to tight coupling if overused
- Use composition when appropriate
""",
        "TCP/IP Model": """
**Introduction**
The TCP/IP model is the foundation of modern internet communication, defining how data is transmitted across networks.

**Core Concepts - The Four Layers**
1. **Application Layer**: User-facing protocols (HTTP, FTP, SMTP, DNS)
2. **Transport Layer**: End-to-end communication (TCP, UDP)
3. **Internet Layer**: Routing and addressing (IP, ICMP)
4. **Link Layer**: Physical network interface (Ethernet, Wi-Fi)

**How It Works**
Data flows down the layers at the sender, with each layer adding its own header. At the receiver, data flows up in reverse.

**TCP vs UDP**
- **TCP**: Reliable, connection-oriented, slower (web, file transfer)
- **UDP**: Unreliable, connectionless, faster (streaming, gaming)

**Real-world Applications**
- Web browsing: HTTP over TCP over IP
- Video streaming: Often uses UDP for speed
- Email: SMTP/POP3 over TCP
- Online gaming: UDP for real-time data

**Key Points to Remember**
- Each layer adds its own header (encapsulation)
- TCP provides reliability through acknowledgments
- IP handles addressing and routing
- Understanding helps debug network issues
"""
    }

    # Try to find relevant theory
    for key, theory in theories.items():
        if key.lower() in concept.lower() or concept.lower() in key.lower():
            return theory

    # Generic theory
    return f"""
**Introduction to {concept}**
{concept} is an important concept in {subject} that forms the foundation for understanding more advanced topics in computer science.

**Core Principles**
The fundamental principles of {concept} involve understanding its purpose, how it operates, and when to apply it in practical scenarios.

**Key Components**
- Definition and purpose of {concept}
- How {concept} works in practice
- Common use cases and applications
- Benefits and limitations

**Practical Applications**
{concept} is widely used in software development and system design to solve specific problems efficiently.

**Summary**
Understanding {concept} is essential for any computer science student as it provides the building blocks for more complex systems.
"""
