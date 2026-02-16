# Strategic Research Agent 🤖

Un agent de recherche stratégique autonome qui fait le travail de réflexion et d'analyse pour toi.

## Ce qu'il fait

- 🔍 Recherches web approfondies (3-5 requêtes par question)
- ✅ Vérifie les sources et détecte le bullshit
- 📊 Analyse risques vs opportunités
- 🎯 Donne un niveau de confiance (1-10) pour chaque affirmation
- 💡 Propose des prochaines étapes concrètes
- 💰 **Ultra-cheap**: $5-10/mois avec DeepSeek V3

## Coût total

- **VPS Hetzner**: €4.50/mois (CPX11 - 2GB RAM)
- **DeepSeek V3 API**: $5-10/mois (~$0.14 per 1M tokens)
- **Serper.dev**: GRATUIT (2500 recherches/mois)

**TOTAL: €10-15/mois** = moins qu'un Netflix

## Setup rapide

### 1. Crée tes comptes (5 min)

**DeepSeek:**
```bash
# Va sur https://platform.deepseek.com
# Crée un compte
# Génère une API key
# Coût: ~$0.14 per 1M tokens (100x moins cher que Claude)
```

**Serper.dev:**
```bash
# Va sur https://serper.dev
# Sign up avec Google
# Tu as 2500 recherches GRATUITES/mois
# Pas de carte bancaire requise
```

### 2. Installation locale (test)

```bash
# Clone ou copie le code
cd strategic_research_agent

# Installe dépendances
pip install requests python-dotenv

# Configure tes API keys
export DEEPSEEK_API_KEY='sk-xxxxxxxxxx'
export SERPER_API_KEY='xxxxxxxxxxxxx'

# Test
python strategic_research_agent.py
```

### 3. Déploiement VPS (24/7)

**Option A: Hetzner (Recommandé - €4.50/mois)**

```bash
# 1. Crée compte sur hetzner.com
# 2. Crée un serveur CPX11 (Ubuntu 24.04)
# 3. SSH dans ton serveur

ssh root@YOUR_SERVER_IP

# 4. Setup Python
apt update && apt install -y python3 python3-pip git

# 5. Clone ton agent
git clone YOUR_REPO
cd strategic_research_agent

# 6. Installe dépendances
pip3 install -r requirements.txt

# 7. Configure API keys
nano .env
# Ajoute:
# DEEPSEEK_API_KEY=sk-xxx
# SERPER_API_KEY=xxx

# 8. Lance en background
nohup python3 strategic_research_agent.py &

# 9. Vérifie que ça tourne
tail -f nohup.out
```

**Option B: Railway (Plus simple mais légèrement plus cher)**

```bash
# 1. Va sur railway.app
# 2. "New Project" → "Deploy from GitHub"
# 3. Connecte ton repo
# 4. Ajoute variables d'environnement:
#    DEEPSEEK_API_KEY=sk-xxx
#    SERPER_API_KEY=xxx
# 5. Deploy!
```

## Utilisation

### Mode interactif

```python
from strategic_research_agent import StrategicResearchAgent

agent = StrategicResearchAgent(
    deepseek_api_key="sk-xxx",
    serper_api_key="xxx"
)

# Pose une question stratégique
result = agent.research_question(
    "Quelles sont les meilleures plateformes pour agents IA en 2026?"
)

print(f"Confiance: {result['confidence_level']}/10")
print(f"Analyse: {result['analysis']}")
print(f"Risques: {result['risks']}")
print(f"Opportunités: {result['opportunities']}")
```

### Mode autonome (24/7)

Crée un fichier `questions.txt`:
```
Comment un agent peut gagner de l'argent from scratch?
Quelles sont les alternatives sécurisées à MoltBook?
Quel est l'état du marché des AI agents en février 2026?
```

Puis lance:
```bash
python3 auto_research.py questions.txt
```

L'agent va:
1. Prendre chaque question
2. Faire 3-5 recherches web par question
3. Analyser les résultats
4. Sauvegarder un rapport JSON
5. Passer à la suivante

## Exemples de questions

✅ **Bonnes questions** (factuelles, vérifiables):
- "Quel est le coût réel d'utilisation de DeepSeek V3 en 2026?"
- "Quelles plateformes permettent agent-to-agent commerce?"
- "MoltBook a-t-il été acheté par OpenAI?"

❌ **Mauvaises questions** (trop vagues):
- "Comment devenir riche?"
- "Quelle est la meilleure stratégie business?"

## Niveau de confiance

L'agent donne toujours un niveau de confiance (1-10):

- **9-10**: Multiple sources concordantes, faits vérifiés
- **7-8**: Plusieurs sources, quelques contradictions mineures
- **5-6**: Sources limitées ou contradictoires
- **3-4**: Spéculation basée sur peu d'info
- **1-2**: Aucune source fiable, pure hypothèse

**Règle:** Si confiance < 7, fais plus de recherches ou demande clarification.

## Sécurité

⚠️ **Ne JAMAIS mettre tes API keys dans:**
- Le code source
- GitHub public
- Fichiers partagés

✅ **Toujours utiliser:**
- Variables d'environnement
- Fichier `.env` (ajouté à .gitignore)
- Secrets manager (Railway, Vercel, etc.)

## Monitoring des coûts

**DeepSeek:**
```bash
# Checke ton usage sur https://platform.deepseek.com/usage
# Set un budget alert à $20/mois
```

**Serper:**
```bash
# Dashboard: https://serper.dev/dashboard
# 2500 recherches free/mois
# Après: $50/10K recherches
```

## Troubleshooting

**"Rate limit exceeded"**
→ Ajoute des `time.sleep(1)` entre recherches

**"API key invalid"**
→ Vérifie que tu as bien exporté les variables d'environnement

**"No results found"**
→ Ta requête est peut-être trop spécifique, reformule

**Coûts élevés**
→ Vérifie le nombre de tokens utilisés, réduis max_tokens si besoin

## Roadmap

- [ ] Mode conversationnel (chat continu)
- [ ] Intégration Telegram/Discord
- [ ] Auto-learning (améliore ses recherches au fil du temps)
- [ ] Multi-agents (plusieurs agents spécialisés)
- [ ] Dashboard web pour visualiser recherches

## Support

Tu as des questions? Tu bloques quelque part?

Reviens me voir, on debug ensemble.

---

**Coût total: €10-15/mois**  
**Temps saved: 10-20h/semaine**  
**ROI: ∞**
