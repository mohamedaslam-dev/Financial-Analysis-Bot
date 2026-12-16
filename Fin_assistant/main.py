import os
from google import genai
from google.genai import types

class GeminiFinancialBot:
    def __init__(self):
        # Initialize the Gemini Client
        self.client = genai.Client(api_key='AIzaSyDvEAB6HQwnBkzm-2UknBafCHgvzjxJ7eI')
        self.model_id = "gemini-2.0-flash" # High speed & large context
        self.uploaded_file = None

    def upload_pdf(self):
        """Find the first PDF and upload it to Gemini's File API"""
        path = next((f for f in os.listdir('.') if f.endswith('.pdf')), None)
        
        if not path:
            print("No PDF found.")
            return False

        print(f"Uploading {path} to Gemini...")
        # Gemini handles the extraction and 'vectorizing' internally
        self.uploaded_file = self.client.files.upload(file=path)
        return True

    def ask_question(self, question: str):
        if not self.uploaded_file:
            return "No document loaded."

        # We send the file and the question together
        # Gemini 'reads' the PDF to answer
        response = self.client.models.generate_content(
            model=self.model_id,
            contents=[
                self.uploaded_file, 
                f"You are a financial expert. Based on the attached PDF, {question}"
            ]
        )
        return response.text

if __name__ == '__main__':
    bot = GeminiFinancialBot()
    if bot.upload_pdf():
        print("Bot is ready!")
        while True:
            user_input = input("Ask about financial health > ")
            if user_input.lower() in ['exit', 'quit']: break
            print(bot.ask_question(user_input))