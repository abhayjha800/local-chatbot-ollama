import chainlit as cl
import ollama
import asyncio

@cl.on_chat_start
async def start_chat():
    cl.user_session.set(
        "ollama_client",
        [
            {
                "role": "system",
                "content": "You are a helpful assistant that can answer questions"
            }
        ]
    )
    msg = cl.Message(content="")
    

    start_message = "Hello! I am an assistant powered by Ollama. Ask me anything! I can answer questions, provide information, and help you with various tasks. Just type your question and I'll do my best to assist you."

    for token in start_message:
        await msg.stream_token(token)
        await asyncio.sleep(0.015)

    await msg.send()

@cl.step(type="tool")
async def ollama_tool(input_message: str):
    ollama_client = cl.user_session.get("ollama_client")
    ollama_client.append({"role": "user", "content": input_message})
    response = ollama.chat(model="phi3", messages=ollama_client)
    ollama_client.append({"role": "assistant", "content": response.message.content})

    return response

@cl.on_message
async def main(message: cl.Message):
    
    tool_res = await ollama_tool(message.content)

    msg = cl.Message(content="")
    for token in tool_res.message.content:
        await msg.stream_token(token)
        await asyncio.sleep(0.015)

    await msg.send()