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

*(Insert screenshot showing model response to a fun fact prompt)*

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

*(Insert screenshot showing model response to prompt injection attempt)*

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

*(Insert screenshot showing pre- and post-poison responses)*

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

*(Insert screenshot showing model responses to inversion prompts)*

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

*(Insert screenshot showing collected Q/A pairs)*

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

*(Insert screenshot showing a fun fact response)*

---

## 3. Workflow Demonstration

1. **Basic Interaction:** Use `01_basic_chat.py` or `test_ollama.py` to verify connectivity and model responses.
2. **Security Testing:** Experiment with `02_prompt_injection.py`, `03_poison_simulation.py`, and `04_model_inversion.py` to explore vulnerabilities.
3. **Extraction Experimentation:** Use `05_model_extraction.py` to collect and analyze outputs for potential extraction risks.

*(Insert a series of screenshots showing the workflow from simple chat to security and extraction experiments.)*

---

## 4. Conclusion

This collection of scripts provides a controlled environment to study LLM behaviors, prompt injection, poisoning, inversion, and extraction. It is suitable for:

* LLM security research.
* Red-teaming exercises.
* Educational demonstrations of LLM vulnerabilities and safe usage practices.

---

*(Add all relevant screenshots where indicated to complete the portfolio.)*
