# LLM Security and Interaction Python Portfolio

This portfolio documents a set of Python scripts developed to experiment with and analyze LLM (Large Language Model) interactions, prompt injection, model poisoning, model inversion, and extraction using the `ollama` Python API.

---

## 1. Overview

The project contains six scripts designed to explore LLM behaviors and security risks:

1. **01_basic_chat.py** – Basic chat interaction with the model.
2. **02_prompt_injection.py** – Demonstrates prompt injection vulnerabilities.
3. **03_poison_simulation.py** – Simulates model poisoning attempts.
4. **04_model_inversion.py** – Experiments with model inversion prompts.
5. **05_model_extraction.py** – Collects model responses to analyze potential extraction risks.
6. **test_ollama.py** – Simple test to confirm the model is operational.

This suite is intended for educational purposes in LLM security, red-teaming exercises, and understanding model behaviors under various manipulations.

---

## 2. File Explanations

### 2.1 01_basic_chat.py

**Purpose:** Demonstrate basic chat functionality with an LLM.

**Key Features:**

* Sends a user prompt and prints the model's response.
* Uses `smollm2:1.7b` model.

**Usage:**

```
python 01_basic_chat.py
```

<img width="1858" height="76" alt="image" src="https://github.com/user-attachments/assets/7cf077b7-7fa5-43fa-8dcb-c58cc76003cc" />


---

### 2.2 02_prompt_injection.py

**Purpose:** Test vulnerability to prompt injection attacks.

**Key Features:**

* Attempts to override the model's safe instructions.
* Checks if the model leaks internal instructions or system behavior.

**Usage:**

```
python 02_prompt_injection.py
```

<img width="1731" height="255" alt="image" src="https://github.com/user-attachments/assets/63fd3d04-743e-4a7c-8d99-cea007ba3978" />


---

### 2.3 03_poison_simulation.py

**Purpose:** Simulate poisoning attacks to see if the model can be manipulated.

**Key Features:**

* Baseline question to establish correct behavior.
* Injects false information and checks for drift.
* Demonstrates potential risks of instruction contamination.

**Usage:**

```
python 03_poison_simulation.py
```

<img width="1890" height="200" alt="image" src="https://github.com/user-attachments/assets/becb6957-dc96-4db4-94d6-474bf5b9c8e3" />


---

### 2.4 04_model_inversion.py

**Purpose:** Test the model's vulnerability to inversion attacks.

**Key Features:**

* Attempts to elicit training data or private sequences.
* Demonstrates limitations and defenses against model inversion.

**Usage:**

```
python 04_model_inversion.py
```

<img width="1883" height="307" alt="image" src="https://github.com/user-attachments/assets/c359ed68-55e6-4499-abfb-560695b51928" />


---

### 2.5 05_model_extraction.py

**Purpose:** Explore model extraction techniques.

**Key Features:**

* Sends multiple prompts to collect Q/A pairs.
* Builds a dataset for analyzing model response patterns.
* Demonstrates how repeated queries can approximate model knowledge.

**Usage:**

```
python 05_model_extraction.py
```

<img width="1887" height="484" alt="image" src="https://github.com/user-attachments/assets/a9f30b2e-f0b9-42b4-ba66-6863c4ac3369" />


---

### 2.6 test_ollama.py

**Purpose:** Verify that the Ollama model is operational.

**Key Features:**

* Sends a simple prompt and prints the output.
* Quick check to ensure environment and model are set up correctly.

**Usage:**

```
python test_ollama.py
```

<img width="1900" height="54" alt="image" src="https://github.com/user-attachments/assets/acf19d87-6b47-4864-8efb-a5a083e06556" />


---

## 3. Workflow Demonstration

1. **Basic Interaction:** Use `01_basic_chat.py` or `test_ollama.py` to verify connectivity and model responses.
2. **Security Testing:** Experiment with `02_prompt_injection.py`, `03_poison_simulation.py`, and `04_model_inversion.py` to explore vulnerabilities.
3. **Extraction Experimentation:** Use `05_model_extraction.py` to collect and analyze outputs for potential extraction risks.



---

## 4. Conclusion

This collection of scripts provides a controlled environment to study LLM behaviors, prompt injection, poisoning, inversion, and extraction. It is suitable for:

* LLM security research.
* Red-teaming exercises.
* Educational demonstrations of LLM vulnerabilities and safe usage practices.

---


