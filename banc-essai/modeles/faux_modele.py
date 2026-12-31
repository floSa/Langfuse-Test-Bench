"""Un faux serveur de modèles, pour essayer le branchement du juge sans carte graphique (bibliothèque standard).

Il répond toujours « vrai ». Lancé dans un conteneur que Langfuse peut joindre :
docker run -d --rm --name banc-modele --network banc-local -v "$PWD/banc-essai/modeles/faux_modele.py:/f.py:ro" python:3.12-alpine python -u /f.py
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Faux(BaseHTTPRequestHandler):
    def do_POST(self):
        demande = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        print(json.dumps(demande, ensure_ascii=False)[:3000])
        champs = demande.get("response_format", {}).get("json_schema", {}).get("schema", {}).get("properties", {"score": {}})
        avis = json.dumps({c: True if c == "score" else "faux modèle" for c in champs})
        message, fin = {"role": "assistant", "content": avis}, "stop"
        if demande.get("tools"):
            message = {"role": "assistant", "content": None, "tool_calls": [
                {"id": "a1", "type": "function", "function": {"name": demande["tools"][0]["function"]["name"], "arguments": avis}}]}
            fin = "tool_calls"
        corps = json.dumps({"id": "f", "object": "chat.completion", "created": 0, "model": demande["model"],
                            "choices": [{"index": 0, "message": message, "finish_reason": fin}],
                            "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def log_message(self, *a):
        pass


ThreadingHTTPServer(("0.0.0.0", 8080), Faux).serve_forever()
