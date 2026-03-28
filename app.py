import uuid
import asyncio
import gradio as gr
from google.adk.sessions import InMemorySessionService
from google.adk.runners  import Runner
from google.genai.types  import Content, Part
from agent import root_agent

# ── ADK setup ────────────────────────────────────────────────────────────────
APP_NAME   = "movie_agent_app"
USER_ID    = "ui_user"
SESSION_ID = str(uuid.uuid4())[:8]

session_service = InMemorySessionService()
asyncio.run(session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID))

runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)

# ── Agent call ────────────────────────────────────────────────────────────────
def chat(message, history):
    print(f"\n[USER] {message}")
    
    user_content = Content(role="user", parts=[Part(text=message)])
    
    for event in runner.run(user_id=USER_ID, session_id=SESSION_ID, new_message=user_content):
        print(f"[EVENT] author={event.author} | final={event.is_final_response()}")
        
        if event.is_final_response() and event.content:
            reply = "".join(p.text for p in event.content.parts if p.text)
            print(f"[AGENT] {reply[:80]}...")
            return reply
    
    print("[AGENT] No response")
    return "(no response)"

# ── UI ────────────────────────────────────────────────────────────────────────
gr.ChatInterface(fn=chat, title="🎬 Movie Agent").launch()