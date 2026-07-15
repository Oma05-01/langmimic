# 🎭 Conversational Avatar Intent Router (LangChain)

A lightweight, model-agnostic backend execution engine designed for interactive 3D digital humans and virtual assistants. Built with modern **LangChain** primitives, this system translates unstructured natural language into structured, real-time tool executions for digital studio workflows and avatar animation control.

---

## ⚡ Overview

When building interactive digital doubles, virtual assistants must do more than generate conversational text—they must interact with external systems, trigger real-time 3D animation blendshapes, and manage production database workflows.

This project implements an **Agentic Tool-Calling Loop** that bypasses fragile string-parsing and manual routing. By leveraging dynamic tool schemas, the engine intercepts user intent, extracts typed parameters, executes backend Python actions, and synthesizes unified conversational responses.

## 🛠️ Key Capabilities

*   **Real-Time Gesture & Animation Triggering:** Translates user requests into structured payload emissions (simulating WebSocket pushes to Unreal Engine 5 / Unity rendering frontends).
*   **Studio Operations Management:** Parses scheduling dates, client names, and session types from conversational English to automate motion capture (mocap) and photogrammetry bookings.
*   **Engine Compatibility Verification:** Dynamically checks digital asset rigs against real-time deployment targets (Unreal Engine 5, Unity, WebRTC, Web).
*   **Model-Agnostic Architecture:** Built with interchangeable LLM bindings, allowing seamless switching between OpenAI (`gpt-4o`), Google Gemini (`gemini-2.5-flash`), or open-weight models via Groq with zero changes to tool definitions or routing logic.
*   **Multi-Intent Handling:** Capable of detecting and sequentially executing multiple asynchronous tool calls from a single user prompt.

---

## 🏗️ Technical Architecture

[ User Input ] ──► [ LangChain Tool-Bound LLM ]
│
┌─────────────┴─────────────┐
▼                           ▼
[ Conversational ]             [ Action Needed ]
│                           │
Direct Text Reply             Emits Tool Call JSON
│
▼
[ Local Python Execution ]
│
Returns Payload
│
▼
[ Synthesized Output ]

### Stack & Libraries
*   **Python 3.10+**
*   **LangChain Core (`langchain-core`):** For `@tool` schema compilation, message state management (`BaseMessage`, `HumanMessage`, `ToolMessage`), and runnable execution loops.
*   **Google Gemini / OpenAI SDKs:** For tool-bound reasoning and parameter extraction.
*   **Pydantic:** For strict runtime type validation of tool arguments.

---

## 🚀 Quick Start

### 1. Clone & Install
```bash
git clone [https://github.com/YourUsername/mimic-avatar-router.git](https://github.com/YourUsername/mimic-avatar-router.git)
cd mimic-avatar-router
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install langchain-core langchain-google-genai python-dotenv
```

### 2. Environment Configuration
Create a .env file in the root directory and add your API key:

## Code snippet
```GOOGLE_API_KEY="your_google_api_key_here"
# Or OPENAI_API_KEY="sk-..." if using ChatOpenAI
```

## 3. Run the Execution Engine
```Bash
python main.py
```

## 🧪 Example Output
**Scenario: Multi-Action Routing (Animation + Technical Query)**

--- [USER INPUT]: 'Give me a warm smile and tell me if your digital doubles run in Unreal Engine 5!' ---
[INTENT DETECTED]: Model triggered 2 tool call(s).
 -> Routing to tool: 'trigger_avatar_gesture' | Arguments: {'gesture': 'warm_smile', 'duration_seconds': 3}
 <- Tool output: WEBSOCKET_EMIT: Playing gesture 'warm_smile' for 3s.
 -> Routing to tool: 'check_engine_compatibility' | Arguments: {'platform': 'Unreal Engine 5'}
 <- Tool output: COMPATIBLE: Fully optimized real-time rigs available for Unreal Engine 5.

[FINAL AVATAR RESPONSE]: I'm giving you a warm smile! And yes, our digital doubles are fully compatible and optimized for Unreal Engine 5.