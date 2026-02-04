from ..llm.ollama import ask_ollama
from ..llm.groq_api import ask_groq
import os
import json
import re


def generate_mcqs(subject: str, concept: str):
    """
    Tool responsible for MCQ generation using AI.
    Generates 10 multiple-choice questions for the given concept.
    """

    prompt = f"""
You are an expert CS educator creating assessment questions.

Subject: {subject}
Concept: {concept}

Create exactly 10 multiple-choice questions to test understanding of {concept}.

Return your response as a JSON array with this exact structure:
[
  {{
    "question": "Question text here?",
    "options": ["Option A", "Option B", "Option C", "Option D"],
    "correct_answer": "The exact correct option",
    "explanation": "Why this is correct"
  }}
]

Requirements:
- Questions should test real understanding, not just memorization
- Options should be plausible (avoid obvious wrong answers)
- Explanations should be educational
- Cover different aspects of the concept
- Return ONLY valid JSON, no extra text

Generate the MCQs now:"""

    try:
        if os.getenv("GROQ_API_KEY"):
            response = ask_groq(prompt, timeout=30)
            if response:
                # Try to extract JSON from the response
                mcqs = extract_mcqs_from_response(response)
                if mcqs and len(mcqs) > 0:
                    return {"mcqs": mcqs[:10]}  # Ensure 10 MCQs
    except Exception as e:
        print(f"Groq skipped in MCQ generation: {str(e)[:30]}")

    try:
        response = ask_ollama(prompt, timeout=30)
        if response and response != "No response generated.":
            mcqs = extract_mcqs_from_response(response)
            if mcqs and len(mcqs) > 0:
                return {"mcqs": mcqs[:10]}
    except Exception as e:
        print(f"Ollama error in MCQ generation: {e}")

    # Fallback: Return predefined MCQs
    return get_fallback_mcqs(subject, concept)


def extract_mcqs_from_response(response: str):
    """Extract JSON array of MCQs from AI response"""
    try:
        # Try to parse the entire response as JSON
        mcqs = json.loads(response)
        if isinstance(mcqs, list):
            return mcqs
    except:
        pass

    # Try to find JSON array in the response
    try:
        # Look for content between [ and ]
        json_match = re.search(r'\[[\s\S]*\]', response)
        if json_match:
            mcqs = json.loads(json_match.group())
            if isinstance(mcqs, list):
                return mcqs
    except:
        pass

    return None


def get_fallback_mcqs(subject: str, concept: str):
    """Return fallback MCQs when AI is unavailable"""
    mcq_database = {
        "OOPS": {
            "Inheritance": [
                {
                    "question": "Which type of inheritance has one parent class and multiple child classes?",
                    "options": ["Hierarchical Inheritance", "Multiple Inheritance", "Multilevel Inheritance", "Single Inheritance"],
                    "correct_answer": "Hierarchical Inheritance",
                    "explanation": "Hierarchical inheritance involves one parent class being inherited by multiple child classes."
                },
                {
                    "question": "What is the main benefit of using inheritance in OOP?",
                    "options": ["Code reusability", "Faster execution", "Less memory usage", "Better security"],
                    "correct_answer": "Code reusability",
                    "explanation": "Inheritance allows code reuse by letting child classes inherit properties and methods from parent classes."
                },
                {
                    "question": "Which keyword is used to inherit a class in most OOP languages?",
                    "options": ["extends/inherits", "import", "include", "derive"],
                    "correct_answer": "extends/inherits",
                    "explanation": "The 'extends' keyword (Java, JavaScript) or 'inherits' concept is used to create inheritance relationships."
                },
                {
                    "question": "Can a child class override methods from the parent class?",
                    "options": ["Yes", "No", "Only private methods", "Only static methods"],
                    "correct_answer": "Yes",
                    "explanation": "Method overriding allows child classes to provide specific implementations of parent class methods."
                },
                {
                    "question": "What relationship does inheritance represent?",
                    "options": ["is-a relationship", "has-a relationship", "uses-a relationship", "makes-a relationship"],
                    "correct_answer": "is-a relationship",
                    "explanation": "Inheritance represents an 'is-a' relationship (e.g., Dog is-a Animal)."
                },
                {
                    "question": "What is a base class also called?",
                    "options": ["Parent class or superclass", "Child class", "Derived class", "Subclass"],
                    "correct_answer": "Parent class or superclass",
                    "explanation": "The base class is also known as parent class or superclass from which other classes inherit."
                },
                {
                    "question": "In multiple inheritance, a class can inherit from how many parent classes?",
                    "options": ["Multiple parent classes", "Only one", "Exactly two", "No parent class"],
                    "correct_answer": "Multiple parent classes",
                    "explanation": "Multiple inheritance allows a class to inherit from more than one parent class."
                },
                {
                    "question": "What problem can occur with multiple inheritance?",
                    "options": ["Diamond problem", "Circular problem", "Override problem", "Compilation problem"],
                    "correct_answer": "Diamond problem",
                    "explanation": "The diamond problem occurs when a class inherits from two classes that have a common base class."
                },
                {
                    "question": "What is method resolution order (MRO)?",
                    "options": ["Order in which methods are searched in inheritance hierarchy", "Order of method execution", "Order of method declaration", "Order of method compilation"],
                    "correct_answer": "Order in which methods are searched in inheritance hierarchy",
                    "explanation": "MRO determines the order in which base classes are searched when looking for a method."
                },
                {
                    "question": "Can a parent class access child class members?",
                    "options": ["No, only child can access parent", "Yes, always", "Only protected members", "Only public members"],
                    "correct_answer": "No, only child can access parent",
                    "explanation": "Inheritance is unidirectional - child classes can access parent members, but not vice versa."
                }
            ],
            "Polymorphism": [
                {
                    "question": "What is compile-time polymorphism also known as?",
                    "options": ["Static polymorphism", "Dynamic polymorphism", "Runtime polymorphism", "Late binding"],
                    "correct_answer": "Static polymorphism",
                    "explanation": "Compile-time polymorphism is also called static polymorphism, achieved through method overloading."
                },
                {
                    "question": "Which of the following is an example of runtime polymorphism?",
                    "options": ["Method overriding", "Method overloading", "Function overloading", "Operator overloading"],
                    "correct_answer": "Method overriding",
                    "explanation": "Method overriding is a form of runtime (dynamic) polymorphism where child classes override parent methods."
                },
                {
                    "question": "What is method overloading?",
                    "options": ["Multiple methods with same name but different parameters", "One method called multiple times", "Inheriting multiple methods", "Creating multiple classes"],
                    "correct_answer": "Multiple methods with same name but different parameters",
                    "explanation": "Method overloading allows multiple methods with the same name but different parameter lists."
                },
                {
                    "question": "How does polymorphism improve code design?",
                    "options": ["Increases flexibility and maintainability", "Reduces memory usage", "Speeds up execution", "Simplifies variable declaration"],
                    "correct_answer": "Increases flexibility and maintainability",
                    "explanation": "Polymorphism enables writing generic code that can work with multiple types, improving flexibility."
                },
                {
                    "question": "What keyword is used for method overriding in Java?",
                    "options": ["@Override", "@Overload", "@Inherit", "@Virtual"],
                    "correct_answer": "@Override",
                    "explanation": "The @Override annotation indicates that a method overrides a parent class method."
                },
                {
                    "question": "Which concept allows treating derived class objects as base class objects?",
                    "options": ["Upcasting", "Downcasting", "Type conversion", "Encapsulation"],
                    "correct_answer": "Upcasting",
                    "explanation": "Upcasting is when a derived class object is treated as a base class object, enabling polymorphism."
                },
                {
                    "question": "What is duck typing in polymorphism?",
                    "options": ["If it walks like a duck and quacks like a duck, it's a duck", "Type checking at runtime", "Static type polymorphism", "Interface implementation"],
                    "correct_answer": "If it walks like a duck and quacks like a duck, it's a duck",
                    "explanation": "Duck typing focuses on what an object can do rather than what it is."
                },
                {
                    "question": "Which type of polymorphism uses virtual functions?",
                    "options": ["Runtime polymorphism", "Compile-time polymorphism", "Static polymorphism", "Template polymorphism"],
                    "correct_answer": "Runtime polymorphism",
                    "explanation": "Virtual functions enable runtime polymorphism through dynamic method dispatch."
                },
                {
                    "question": "What is ad-hoc polymorphism?",
                    "options": ["Function/operator overloading", "Inheritance-based polymorphism", "Interface implementation", "Generic programming"],
                    "correct_answer": "Function/operator overloading",
                    "explanation": "Ad-hoc polymorphism allows functions or operators to work with different types through overloading."
                }
            ]
        },
        "OS": {
            "Deadlocks": [
                {
                    "question": "How many necessary conditions must hold simultaneously for a deadlock to occur?",
                    "options": ["4", "3", "2", "5"],
                    "correct_answer": "4",
                    "explanation": "Four conditions must hold: Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait."
                },
                {
                    "question": "Which deadlock condition states that resources cannot be forcibly taken from processes?",
                    "options": ["No Preemption", "Hold and Wait", "Mutual Exclusion", "Circular Wait"],
                    "correct_answer": "No Preemption",
                    "explanation": "No Preemption means resources cannot be forcibly removed from a process holding them."
                },
                {
                    "question": "What is the circular wait condition in deadlock?",
                    "options": ["Processes form a circular chain waiting for resources", "Processes wait in a queue", "Processes share resources circularly", "Resources are allocated in circular order"],
                    "correct_answer": "Processes form a circular chain waiting for resources",
                    "explanation": "Circular wait occurs when there's a circular chain of processes, each waiting for a resource held by the next."
                },
                {
                    "question": "Which algorithm is used for deadlock detection?",
                    "options": ["Resource Allocation Graph", "Shortest Job First", "Round Robin", "Priority Scheduling"],
                    "correct_answer": "Resource Allocation Graph",
                    "explanation": "Resource Allocation Graph (RAG) is used to detect deadlocks by finding cycles in the graph."
                },
                {
                    "question": "What is the Ostrich Algorithm for handling deadlocks?",
                    "options": ["Ignoring the problem", "Detecting and recovering", "Prevention", "Avoidance"],
                    "correct_answer": "Ignoring the problem",
                    "explanation": "The Ostrich Algorithm simply ignores deadlocks, assuming they're rare enough to not warrant overhead."
                },
                {
                    "question": "Which algorithm is used to avoid deadlocks?",
                    "options": ["Banker's Algorithm", "FIFO", "LRU", "Round Robin"],
                    "correct_answer": "Banker's Algorithm",
                    "explanation": "Banker's Algorithm ensures safe state by checking if resource allocation leads to deadlock."
                },
                {
                    "question": "What is a safe state in deadlock avoidance?",
                    "options": ["System can allocate resources without entering deadlock", "No processes are running", "All resources are available", "Deadlock has occurred"],
                    "correct_answer": "System can allocate resources without entering deadlock",
                    "explanation": "A safe state guarantees there exists at least one sequence of resource allocation that avoids deadlock."
                },
                {
                    "question": "What is a wait-for graph used for?",
                    "options": ["Deadlock detection", "Process scheduling", "Memory allocation", "I/O operations"],
                    "correct_answer": "Deadlock detection",
                    "explanation": "Wait-for graph represents processes waiting for resources; a cycle indicates deadlock."
                },
                {
                    "question": "How can we prevent the circular wait condition?",
                    "options": ["Order resources and request them in increasing order", "Use more resources", "Increase process priority", "Use multithreading"],
                    "correct_answer": "Order resources and request them in increasing order",
                    "explanation": "Ordering resources and requesting them sequentially prevents circular dependencies."
                },
                {
                    "question": "What is resource preemption in deadlock recovery?",
                    "options": ["Forcibly taking resources from processes", "Allocating more resources", "Killing all processes", "Restarting the system"],
                    "correct_answer": "Forcibly taking resources from processes",
                    "explanation": "Resource preemption involves taking resources from some processes to break the deadlock."
                }
            ]
        },
        "DBMS": {
            "Normalization": [
                {
                    "question": "What is the main goal of database normalization?",
                    "options": ["Reduce data redundancy", "Increase query speed", "Add more tables", "Encrypt data"],
                    "correct_answer": "Reduce data redundancy",
                    "explanation": "Normalization primarily aims to reduce data redundancy and improve data integrity."
                },
                {
                    "question": "Which normal form eliminates repeating groups?",
                    "options": ["1NF", "2NF", "3NF", "BCNF"],
                    "correct_answer": "1NF",
                    "explanation": "First Normal Form (1NF) requires atomic values and elimination of repeating groups."
                },
                {
                    "question": "What does 2NF eliminate?",
                    "options": ["Partial dependencies", "Transitive dependencies", "Repeating groups", "All dependencies"],
                    "correct_answer": "Partial dependencies",
                    "explanation": "Second Normal Form (2NF) eliminates partial dependencies on composite primary keys."
                },
                {
                    "question": "Which normal form eliminates transitive dependencies?",
                    "options": ["3NF", "2NF", "1NF", "4NF"],
                    "correct_answer": "3NF",
                    "explanation": "Third Normal Form (3NF) eliminates transitive dependencies between non-key attributes."
                },
                {
                    "question": "What is denormalization?",
                    "options": ["Intentionally adding redundancy for performance", "Removing all normal forms", "Creating backup tables", "Encrypting normalized data"],
                    "correct_answer": "Intentionally adding redundancy for performance",
                    "explanation": "Denormalization adds redundancy to improve query performance, trading consistency for speed."
                },
                {
                    "question": "What does BCNF stand for?",
                    "options": ["Boyce-Codd Normal Form", "Binary Coded Normal Form", "Basic Composite Normal Form", "Boyce Complex Normal Form"],
                    "correct_answer": "Boyce-Codd Normal Form",
                    "explanation": "BCNF (Boyce-Codd Normal Form) is a stricter version of 3NF dealing with functional dependencies."
                },
                {
                    "question": "Which normal form deals with multi-valued dependencies?",
                    "options": ["4NF", "3NF", "2NF", "BCNF"],
                    "correct_answer": "4NF",
                    "explanation": "Fourth Normal Form (4NF) eliminates multi-valued dependencies."
                },
                {
                    "question": "What is a functional dependency?",
                    "options": ["When one attribute determines another", "When tables are linked", "When data is encrypted", "When indexes are created"],
                    "correct_answer": "When one attribute determines another",
                    "explanation": "Functional dependency exists when the value of one attribute uniquely determines another."
                },
                {
                    "question": "What type of anomaly can occur in unnormalized databases?",
                    "options": ["Insertion, deletion, and update anomalies", "Only insertion anomalies", "Only performance anomalies", "Compilation anomalies"],
                    "correct_answer": "Insertion, deletion, and update anomalies",
                    "explanation": "Unnormalized databases can suffer from insertion, deletion, and update anomalies due to redundancy."
                },
                {
                    "question": "What is a candidate key?",
                    "options": ["Minimal set of attributes that uniquely identify a tuple", "Any attribute in a table", "Foreign key reference", "Index column"],
                    "correct_answer": "Minimal set of attributes that uniquely identify a tuple",
                    "explanation": "A candidate key is a minimal superkey that can uniquely identify tuples in a relation."
                }
            ]
        },
        "CN": {
            "TCP/IP Model": [
                {
                    "question": "How many layers does the TCP/IP model have?",
                    "options": ["4", "7", "5", "3"],
                    "correct_answer": "4",
                    "explanation": "The TCP/IP model has 4 layers: Application, Transport, Internet, and Link."
                },
                {
                    "question": "Which layer is responsible for end-to-end communication?",
                    "options": ["Transport Layer", "Application Layer", "Internet Layer", "Link Layer"],
                    "correct_answer": "Transport Layer",
                    "explanation": "The Transport Layer (TCP/UDP) handles end-to-end communication and reliability."
                },
                {
                    "question": "Which protocol operates at the Internet layer?",
                    "options": ["IP", "TCP", "HTTP", "Ethernet"],
                    "correct_answer": "IP",
                    "explanation": "IP (Internet Protocol) operates at the Internet layer for routing and addressing."
                },
                {
                    "question": "What is the main difference between TCP and UDP?",
                    "options": ["TCP is reliable, UDP is not", "UDP is slower", "TCP uses more bandwidth", "UDP requires handshake"],
                    "correct_answer": "TCP is reliable, UDP is not",
                    "explanation": "TCP provides reliable, connection-oriented communication, while UDP is connectionless."
                },
                {
                    "question": "Which layer does HTTP operate at?",
                    "options": ["Application Layer", "Transport Layer", "Internet Layer", "Link Layer"],
                    "correct_answer": "Application Layer",
                    "explanation": "HTTP is an application layer protocol used for web communication."
                },
                {
                    "question": "What is the three-way handshake in TCP?",
                    "options": ["SYN, SYN-ACK, ACK", "ACK, ACK, ACK", "SYN, ACK, FIN", "CONNECT, SEND, CLOSE"],
                    "correct_answer": "SYN, SYN-ACK, ACK",
                    "explanation": "TCP connection establishment uses a three-way handshake: SYN, SYN-ACK, and ACK."
                },
                {
                    "question": "What does ARP stand for?",
                    "options": ["Address Resolution Protocol", "Automatic Routing Protocol", "Application Request Protocol", "Advanced Relay Protocol"],
                    "correct_answer": "Address Resolution Protocol",
                    "explanation": "ARP (Address Resolution Protocol) maps IP addresses to MAC addresses."
                },
                {
                    "question": "Which protocol is used for sending emails?",
                    "options": ["SMTP", "HTTP", "FTP", "TCP"],
                    "correct_answer": "SMTP",
                    "explanation": "SMTP (Simple Mail Transfer Protocol) is used for sending emails."
                },
                {
                    "question": "What is the maximum size of an IPv4 address?",
                    "options": ["32 bits", "64 bits", "128 bits", "16 bits"],
                    "correct_answer": "32 bits",
                    "explanation": "IPv4 addresses are 32 bits long, typically written as four octets (e.g., 192.168.1.1)."
                },
                {
                    "question": "What is the purpose of DNS?",
                    "options": ["Translate domain names to IP addresses", "Encrypt data", "Route packets", "Compress data"],
                    "correct_answer": "Translate domain names to IP addresses",
                    "explanation": "DNS (Domain Name System) translates human-readable domain names into IP addresses."
                }
            ]
        }
    }

    # Try to get specific MCQs for the concept
    if subject in mcq_database and concept in mcq_database[subject]:
        return {"mcqs": mcq_database[subject][concept][:10]}

    # Try partial matching
    if subject in mcq_database:
        for stored_concept, mcqs in mcq_database[subject].items():
            if stored_concept.lower() in concept.lower() or concept.lower() in stored_concept.lower():
                return {"mcqs": mcqs[:10]}

    # Generic MCQs as fallback
    mcqs = []
    for i in range(1, 11):
        mcqs.append({
            "question": f"Question {i}: What is a key aspect of {concept} in {subject}?",
            "options": [
                f"The fundamental principle behind {concept}",
                f"An alternative approach to {concept}",
                f"A common misconception about {concept}",
                f"An advanced implementation of {concept}"
            ],
            "correct_answer": f"The fundamental principle behind {concept}",
            "explanation": f"Understanding the fundamental principles of {concept} is essential for mastering {subject}."
        })

    return {"mcqs": mcqs}
