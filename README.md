# LLM API Calling Assignments with Python

An educational repository designed to teach basic-to-advanced interaction workflows using the Groq Python SDK, covering state preservation, hyperparameter exploration, metadata monitoring, and streaming responses.

## Repository Layout

* **`tasks.py`**: Cleaned executable student script hosting 8 distinct, self-contained educational milestone tasks.
* **`.env`** *(To be created manually)*: Environment configuration profile holding private authentication tokens and parameters.

---

## Technical Breakdown of Tasks

### [Task 1] Ask Anything
* **Concept Focus:** Synchronous execution of single-turn messaging objects.
* **Mechanism:** Submits a fixed parameter string array, parses the unstructured JSON generation from `choices[0].message.content`, and evaluates basic error-handling behavior.

### [Task 2] Q&A Bot (Loop)
* **Concept Focus:** Decoupled runtime prompt input structures.
* **Mechanism:** Orchestrates an ongoing execution engine that collects console inputs natively via standard I/O streams and fires separate API request contexts, dropping context state between requests.

### [Task 3] Chatbot with Memory
* **Concept Focus:** Stateful persistence & history concatenation.
* **Mechanism:** Dynamically tracks conversation parameters by manually caching array blocks of previous strings, recursively updating them with both `"role": "user"` and `"role": "assistant"` metadata flags to preserve long-term context memory.

### [Task 4] Streaming Chatbot
* **Concept Focus:** Real-time token parsing & connection multiplexing.
* **Mechanism:** Configures `stream=True` to process standard generator iterations sequentially, reducing perceived time-to-first-token (TTFT) by outputting structural segments as they are finalized by the remote endpoint.

### [Task 5] Persona Bot
* **Concept Focus:** Systematic system context tuning.
* **Mechanism:** Overrides global behavioral baseline criteria using a custom system prompt sequence (`"role": "system"`), evaluating the explicit boundaries that restrict the vocabulary and tone of an open-ended assistant.

### [Task 6] Language Translator
* **Concept Focus:** Single-purpose application utility alignment.
* **Mechanism:** Uses localized system prompts to convert a general-purpose model into a specialized language parser, demonstrating how to build focused micro-utilities without training custom model parameters.

### [Task 7] Temperature Experiment
* **Concept Focus:** Deterministic vs. creative token optimization.
* **Mechanism:** Evaluates programmatic variance by executing identical text requests sequentially across three variations: `0.0` (fully focused), `0.7` (balanced), and `1.5` (highly randomized/experimental).

### [Task 8] Token Counter
* **Concept Focus:** API monitoring and parameter limits.
* **Mechanism:** Measures input complexity versus completion limitations. It enforces structural context limits via `max_tokens=10`, logs token variations through `response.usage`, and captures programmatic interruptions via `finish_reason`.

---

## Configuration & Deployment

### 1. Requirements Configuration
Install the required environment variables and the official platform-optimized interface kit:
```bash
pip install groq python-dotenv
