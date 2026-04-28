import json
import re

def parse_llm_response(result):
    """Parse respons JSON dari LLM"""
    try:
        content = result.get("response") or result
        
        # Hapus markdown code fence
        content = re.sub(r"```json\n|\n```", "", content)
        
        parsed = json.loads(content)
        return parsed.get("recipe")
    except Exception as e:
        raise Exception(f"Invalid JSON from LLM: {str(e)}")