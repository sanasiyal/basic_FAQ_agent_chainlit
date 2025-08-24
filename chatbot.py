import chainlit as cl
from agents import Runner
from main import agent, config

@cl.on_chat_start
async def handle_start():
   cl.user_session.set("history", [])
   await cl.Message(content= "Hello, How can i help you?").send()



@cl.on_message
async def handle_message(message: cl.Message):
   
   history = cl.user_session.get("history")

   history.append({"role": "user", "content": message.content})

   
   
   result = await Runner.run(
      agent,
      input=history,
      run_config=config
   )

   
   await cl.Message(
        content=f"Ai response: {result.final_output}").send()


