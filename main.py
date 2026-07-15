import os
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage, BaseMessage
from langchain_google_genai import ChatGoogleGenerativeAI
# Load OPENAI_API_KEY from .env
load_dotenv()

# ==========================================
# STEP 1: DEFINE TOOLS (Your old "Django Actions")
# ==========================================
# Notice: Type hints and docstrings are CRITICAL. 
# LangChain compiles these into the strict JSON schema sent to the LLM.

@tool
def book_mocap_session(client_name: str, date: str, session_type: str) -> str:
    """Books a motion capture or 3D avatar scanning session in the studio.
    
    Args:
        client_name: The name of the client or company requesting the booking.
        date: Requested date in YYYY-MM-DD format.
        session_type: Must be 'photogrammetry', 'facial_mocap', or 'full_body'.
    """
    # In production, your Django ORM / database write logic lives here
    return f"DATABASE_SUCCESS: Confirmed {session_type} session for '{client_name}' on {date}."

@tool
def trigger_avatar_gesture(gesture: str, duration_seconds: int) -> str:
    """Triggers a real-time animation blendshape or gesture on the digital avatar interface.
    
    Args:
        gesture: The animation trigger (e.g., 'warm_smile', 'nod_agreement', 'thinking_pose').
        duration_seconds: How long the gesture should hold in seconds.
    """
    # In production, this pushes a WebSocket payload to Unreal Engine or a frontend renderer
    return f"WEBSOCKET_EMIT: Playing gesture '{gesture}' for {duration_seconds}s."

@tool
def check_engine_compatibility(platform: str) -> str:
    """Checks if a digital double asset can be natively deployed to a specific software or engine.
    
    Args:
        platform: The target deployment engine (e.g., 'Unreal Engine 5', 'Unity', 'WebRTC').
    """
    supported = ["unreal engine 5", "unity", "webrtc", "web"]
    if platform.lower() in supported:
        return f"COMPATIBLE: Fully optimized real-time rigs available for {platform}."
    return f"INCOMPATIBLE: Custom API wrapper required for {platform} deployment."


# ==========================================
# STEP 2: BUILD THE AGENT EXECUTION CORE
# ==========================================
def run_avatar_backend(user_prompt: str):
    print(f"\n--- [USER INPUT]: '{user_prompt}' ---")
    
    # 1. Initialize the model and bind the tools directly to its reasoning engine
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)    
    tools = [book_mocap_session, trigger_avatar_gesture, check_engine_compatibility]
    llm_with_tools = llm.bind_tools(tools)
    
    # 2. Invoke the model with the initial message
    messages: list[BaseMessage] = [HumanMessage(content=user_prompt)]
    ai_msg = llm_with_tools.invoke(messages)
    messages.append(ai_msg)
    
    # 3. Check if the LLM decided to call any tools (replacing manual JSON parsing!)
    if not ai_msg.tool_calls:
        print(f"[DIRECT RESPONSE]: {ai_msg.content}")
        return
        
    print(f"[INTENT DETECTED]: Model triggered {len(ai_msg.tool_calls)} tool call(s).")
    
    # 4. Execute the routing loop (Replacing your manual HTTP routing loop!)
    tool_map = {t.name: t for t in tools}
    
    for tool_call in ai_msg.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        print(f" -> Routing to tool: '{tool_name}' | Arguments: {tool_args}")
        
        # Execute the targeted Python function
        selected_tool = tool_map[tool_name]
        tool_output = selected_tool.invoke(tool_args)
        print(f" <- Tool output: {tool_output}")
        
        # Feed the execution result back into the memory stack
        messages.append(ToolMessage(tool_call_id=tool_call["id"], content=tool_output))
        
    # 5. Let the LLM synthesize a natural language response from the tool outputs
    final_response = llm_with_tools.invoke(messages)
    print(f"\n[FINAL AVATAR RESPONSE]: {final_response.content}")


# ==========================================
# STEP 3: RUN TEST SCENARIOS
# ==========================================
if __name__ == "__main__":
    # Scenario A: Requires a database write operation
    run_avatar_backend("Hi! I'm Sarah from Apex Games. Can we book a full_body scan for 2026-08-14?")
    
    # Scenario B: Requires dual-action routing (WebSocket animation + technical query)
    run_avatar_backend("Give me a warm smile and tell me if your digital doubles run in Unreal Engine 5!")
    
    # Scenario C: Pure conversational intent (No tool triggered)
    run_avatar_backend("What makes a digital double look realistic?")