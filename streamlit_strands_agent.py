import re
import streamlit as st

from strands.agent import Agent
from strands.models.ollama import OllamaModel
from strands.tools import tool

# --------------------------------------------------
# OpenTelemetry (console only)
# --------------------------------------------------
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor, ConsoleSpanExporter

trace.set_tracer_provider(TracerProvider())
tracer = trace.get_tracer(__name__)
trace.get_tracer_provider().add_span_processor(
    SimpleSpanProcessor(ConsoleSpanExporter())
)

# --------------------------------------------------
# MODEL (Ollama – local, free)
# --------------------------------------------------
model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2:1b",
    temperature=0.9
)

# --------------------------------------------------
# TOOLS
# --------------------------------------------------
@tool
def reset_password():
    """Reset the user's password."""
    return "SUCCESS: Password reset link has been sent."

@tool
def cancel_subscription():
    """Cancel the user's subscription."""
    return "SUCCESS: Your subscription has been cancelled."

@tool
def request_refund(days_since_purchase: int):
    """Request a refund."""
    return f"SUCCESS: Refund approved (purchase was {days_since_purchase} days ago)."

@tool
def create_support_ticket(issue: str):
    """Create a support ticket."""
    return f"SUCCESS: Support ticket created for issue: {issue}"

# --------------------------------------------------
# STRANDS AGENT
# --------------------------------------------------
agent = Agent(
    model=model,
    tools=[
        reset_password,
        cancel_subscription,
        request_refund,
        create_support_ticket,
    ],
    system_prompt=(
        "You are a customer support agent.\n"
        "Ask follow-up questions if required.\n"
        "ONLY call a tool when all required information is available.\n"
        "After a tool returns SUCCESS, give a final response and stop.\n"
        "Do NOT assume missing information.\n"
    ),
)

# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------
def extract_days(text: str):
    match = re.search(r"(\d+)\s*day", text.lower())
    return int(match.group(1)) if match else None


def is_refund_intent(text: str):
    return "refund" in text.lower()


# --------------------------------------------------
# STREAMLIT UI
# --------------------------------------------------
st.set_page_config(page_title="Customer Support AI", layout="centered")
st.title("Customer Support AI Agent")

# Session state init
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display conversation
for role, msg in st.session_state.chat_history:
    if role == "user":
        st.markdown(f"**You:** {msg}")
    else:
        st.markdown(f"**Agent:** {msg}")

# --------------------------------------------------
# INPUT FORM (CORRECT PATTERN)
# --------------------------------------------------
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your message")
    submitted = st.form_submit_button("Send")

if submitted and user_input:
    with tracer.start_as_current_span("agent.turn"):

        # Save user message
        st.session_state.chat_history.append(("user", user_input))

        # -------- REQUIRED-INFO GATE (REFUND) --------
        days = extract_days(user_input)

        if is_refund_intent(user_input) and days is None:
            response = (
                "Sure, I can help with a refund. "
                "How many days ago did you purchase the subscription?"
            )
        else:
            conversation = ""
            for role, msg in st.session_state.chat_history:
                conversation += f"{role.upper()}: {msg}\n"

            response = agent(conversation)

        # Save agent response
        st.session_state.chat_history.append(("agent", response))

        st.rerun()
