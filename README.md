# 🎬 Agentic-AI Movie Night Planner

Ein **Agentic-AI System**, das autonom einen Film-Abend plant.

## Was ist Agentic-AI?

**Agent-AI** vs **Agentic-AI**:

| Feature | Agent-AI | Agentic-AI |
|---------|----------|------------|
| Planning | Vorgegebene Schritte | Autonome Planung |
| Tools | Einzelne Tools | Tool-Orchestrierung |
| Entscheidungen | Regelbasiert | Kontext-bewusst |
| Anpassung | Statisch | Dynamisch |

**Dieses Projekt zeigt:**
- ✅ Autonome Task-Planung (LLM plant die Schritte)
- ✅ Multi-Tool-Orchestrierung (Wetter → Film → Essen → Zeitplan)
- ✅ Kontextuelle Entscheidungen (Wetter beeinflusst Empfehlung)
- ✅ Ergebnis-Synthese (LLM kombiniert alle Infos)

## 🚀 Installation

```bash
# 1. Dependencies installieren
pip install -r requirements.txt

# 2. .env erstellen
cp .env.example .env

# 3. OpenAI API Key eintragen
# Öffne .env und füge deinen Key ein:
# OPENAI_API_KEY=sk-...
```

## ▶️ Verwendung

```bash
python main.py
```

**Beispiel-Anfragen:**
- "Ich möchte heute Abend einen Film schauen"
- "Plane einen Film-Abend - wir lieben Sci-Fi"
- "Film-Abend mit Comedy und Sushi"

## 🏗️ Architektur