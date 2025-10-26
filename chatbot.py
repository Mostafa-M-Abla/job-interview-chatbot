import os
import system_message
import re

from openai import OpenAI
from dotenv import load_dotenv, find_dotenv

"""
Job Interview Chat Bot Application 

Bot can answer typical interview questions asked for Mostafa Abla

Functions:
----------
run:
	This function starts the application and returns the response
"""

_ = load_dotenv(find_dotenv())

# Use the OpenAI API Key from the environment to create the client
client = OpenAI(
    api_key=os.environ.get('OPENAI_API_KEY')
)

model = "gpt-4.1"
temperature = 0.05
max_tokens = 500

#The context is used to accumulate the messages, because each time we need to send the whole chat history including the
# system message to the gpt api to get the next response
context = [{'role': 'system', 'content': system_message.get_system_message()}]


def format_response(text):
	"""Format response - currently returns plain text for Gradio (which handles markdown)"""
	# Gradio handles markdown natively, so we can return the text as-is
	return text




def get_completion_from_messages(context):
    """function used to send the whole context to the gpt API and get the response to the last user message"""
    completion = client.chat.completions.create(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        messages=context
    )
    return completion.choices[0].message.content



def chat(user_question, history):
	"""
	Process user question and return chatbot response.

	Args:
		user_question (str): The question asked by the user
		history: Chat history from Gradio (not used, we maintain our own context)

	Returns:
		str: The chatbot's response
	"""

	if not user_question or user_question.strip() == '':
		return "Please ask me a question about Mostafa Abla."

	# Add user message to context
	context.append({'role': 'user', 'content': user_question})

	# Get response from OpenAI
	response = get_completion_from_messages(context)
	response = format_response(response)

	# Add assistant response to context
	context.append({'role': 'assistant', 'content': response})

	return response





