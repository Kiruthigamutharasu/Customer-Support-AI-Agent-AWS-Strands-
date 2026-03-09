# Customer Support AI Agent (AWS Strands)

An **AI-powered customer support assistant** built using **AWS Strands Agents SDK**, **Ollama**, and **Streamlit**.

This agent can automatically assist users with common support tasks such as:

* Password reset
* Subscription cancellation
* Refund requests
* Creating support tickets

The agent uses **tool calling** to perform actions and **OpenTelemetry tracing** for observability.

---

# Features

* AI customer support agent using **AWS Strands**
* **Local LLM inference using Ollama (Llama 3.2)**
* **Tool calling for support workflows**
* **Streamlit chat interface**
* **OpenTelemetry tracing for debugging**
* Structured conversation memory
* Intelligent follow-up questions

---

# Architecture

```
User (Streamlit UI)
        │
        ▼
 AWS Strands Agent
        │
        ▼
   Ollama LLM
        │
        ▼
   Tool Execution
(reset password, refund, etc.)
```

---

# Tech Stack

* **AWS Strands Agents SDK**
* **Ollama**
* **Llama 3.2 1B**
* **Streamlit**
* **Python**
* **OpenTelemetry**

---

# Project Structure

```
customer-support-ai-agent/
│
├── app.py                # Main Streamlit application
├── requirements.txt      # Dependencies
└── README.md
```

---

# Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/customer-support-ai-agent.git
cd customer-support-ai-agent
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Install Ollama

Download Ollama:

[https://ollama.com](https://ollama.com)

Pull the model:

```bash
ollama pull llama3.2:1b
```

Start Ollama server:

```bash
ollama serve
```

---

### 4. Run the Streamlit app

```bash
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

# Example Interactions

### Reset Password

User:

```
I forgot my password
```

Agent:

```
SUCCESS: Password reset link has been sent.
```

---

### Refund Request

User:

```
I want a refund
```

Agent:

```
How many days ago did you purchase the subscription?
```

User:

```
3 days ago
```

Agent:

```
SUCCESS: Refund approved (purchase was 3 days ago).
```

---

# Tools Implemented

| Tool                  | Description               |
| --------------------- | ------------------------- |
| reset_password        | Sends password reset link |
| cancel_subscription   | Cancels user subscription |
| request_refund        | Processes refund request  |
| create_support_ticket | Creates support ticket    |

---

# Observability

The application integrates **OpenTelemetry** to trace agent interactions.

Example trace span:

```
agent.turn
```

Traces are exported to the **console using ConsoleSpanExporter**.

---

# Future Improvements

* Add database for ticket storage
* Integrate with real customer support APIs
* Deploy on AWS
* Add authentication
* Support multiple LLMs

---


