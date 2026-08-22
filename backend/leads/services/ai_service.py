import json
import os
from dataclasses import dataclass

class AIServiceError(Exception): pass
@dataclass
class Insight: summary: str; next_action: str

class LeadAIService:
    def generate(self, lead):
        if os.getenv("AI_MOCK_MODE", "True").lower() == "true" or os.getenv("AI_PROVIDER", "mock") == "mock":
            return self._mock(lead.notes)
        if os.getenv("AI_PROVIDER") != "openai" or not os.getenv("OPENAI_API_KEY"):
            raise AIServiceError("AI is not configured. Set AI_MOCK_MODE=True or provide an OpenAI API key.")
        try:
            from openai import OpenAI
            client = OpenAI(api_key=os.environ["OPENAI_API_KEY"], timeout=15)
            prompt = f"You are a sales CRM assistant. Based only on these lead notes, return JSON with concise summary and one practical next_action. Do not invent facts. Notes: {lead.notes}"
            response = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role":"user", "content": prompt}], response_format={"type":"json_object"})
            data = json.loads(response.choices[0].message.content)
            if not data.get("summary") or not data.get("next_action"): raise ValueError("Missing required fields")
            return Insight(data["summary"], data["next_action"])
        except Exception as exc:
            raise AIServiceError("Unable to generate AI insight. Please try again.") from exc
    def _mock(self, notes):
        first = " ".join(notes.split())
        summary = first[:220] + ("..." if len(first) > 220 else "")
        return Insight(summary=f"Lead notes indicate: {summary}", next_action="Review the notes and follow up with the lead on their stated interest or concern.")

