#!/usr/bin/env python3
"""
Strategic Research Agent
Un agent qui fait le travail de réflexion et recherche stratégique
Utilise DeepSeek V3 pour minimiser les coûts
"""

import os
import json
import requests
from datetime import datetime
from typing import List, Dict, Optional
import time

class StrategicResearchAgent:
    """
    Agent de recherche stratégique qui:
    - Fait des recherches web approfondies
    - Vérifie les sources
    - Identifie bullshit vs faits
    - Analyse risques/opportunités
    - Donne niveau de confiance
    - Challenge les suppositions
    """
    
    def __init__(self, deepseek_api_key: str, serper_api_key: str):
        """
        Args:
            deepseek_api_key: Clé API DeepSeek (compatible OpenAI)
            serper_api_key: Clé API Serper.dev pour recherches web (gratuit 2500/mois)
        """
        self.deepseek_api_key = deepseek_api_key
        self.serper_api_key = serper_api_key
        self.deepseek_endpoint = "https://api.deepseek.com/v1/chat/completions"
        self.serper_endpoint = "https://google.serper.dev/search"
        
        self.conversation_history = []
        self.research_log = []
        
    def web_search(self, query: str, num_results: int = 10) -> List[Dict]:
        """
        Fait une recherche web via Serper.dev
        
        Args:
            query: Requête de recherche
            num_results: Nombre de résultats
            
        Returns:
            Liste de résultats avec title, link, snippet
        """
        headers = {
            'X-API-KEY': self.serper_api_key,
            'Content-Type': 'application/json'
        }
        
        payload = {
            'q': query,
            'num': num_results
        }
        
        try:
            response = requests.post(
                self.serper_endpoint,
                headers=headers,
                json=payload,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            results = []
            for item in data.get('organic', []):
                results.append({
                    'title': item.get('title', ''),
                    'link': item.get('link', ''),
                    'snippet': item.get('snippet', ''),
                    'date': item.get('date', 'N/A')
                })
            
            # Log la recherche
            self.research_log.append({
                'timestamp': datetime.now().isoformat(),
                'query': query,
                'num_results': len(results)
            })
            
            return results
            
        except Exception as e:
            print(f"Erreur recherche web: {e}")
            return []
    
    def think(self, prompt: str, system_prompt: Optional[str] = None) -> Dict:
        """
        Utilise DeepSeek V3 pour réfléchir
        
        Args:
            prompt: La question/instruction
            system_prompt: Instructions système optionnelles
            
        Returns:
            Dict avec response et confidence_level
        """
        if system_prompt is None:
            system_prompt = """Tu es un agent de recherche stratégique expert.
            
Ta mission:
- Analyser des informations de manière critique
- Distinguer faits vérifiés vs spéculation
- Identifier les risques et opportunités
- Challenger les suppositions
- Donner un niveau de confiance (1-10) pour chaque affirmation
- Être honnête sur ce que tu ne sais pas

IMPORTANT:
- Si tu ne sais pas, DIS-LE
- Si tu spécules, MARQUE-LE clairement
- Vérifie toujours tes sources
- Note de 1 à 10 ta certitude

Format de réponse:
{
    "analysis": "Ton analyse détaillée",
    "confidence_level": 7,
    "reasoning": "Pourquoi ce niveau de confiance",
    "risks": ["Risque 1", "Risque 2"],
    "opportunities": ["Opportunité 1"],
    "next_steps": ["Action 1", "Action 2"]
}
"""
        
        messages = [
            {"role": "system", "content": system_prompt}
        ]
        
        # Ajoute l'historique de conversation
        messages.extend(self.conversation_history)
        
        # Ajoute le nouveau message
        messages.append({"role": "user", "content": prompt})
        
        headers = {
            "Authorization": f"Bearer {self.deepseek_api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "deepseek-chat",
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 2000
        }
        
        try:
            response = requests.post(
                self.deepseek_endpoint,
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            
            assistant_message = data['choices'][0]['message']['content']
            
            # Update conversation history
            self.conversation_history.append({"role": "user", "content": prompt})
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            # Essaye de parser comme JSON
            try:
                result = json.loads(assistant_message)
            except:
                result = {
                    "analysis": assistant_message,
                    "confidence_level": 5,
                    "reasoning": "Format libre, non structuré"
                }
            
            return result
            
        except Exception as e:
            print(f"Erreur DeepSeek API: {e}")
            return {
                "analysis": f"Erreur: {str(e)}",
                "confidence_level": 0,
                "reasoning": "Échec API"
            }
    
    def research_question(self, question: str) -> Dict:
        """
        Recherche approfondie sur une question
        
        Process:
        1. Fait 3-5 recherches web ciblées
        2. Analyse les résultats
        3. Vérifie la cohérence entre sources
        4. Donne une réponse avec niveau de confiance
        
        Args:
            question: La question à rechercher
            
        Returns:
            Analyse complète avec sources
        """
        print(f"\n🔍 RECHERCHE: {question}\n")
        
        # Étape 1: Générer des requêtes de recherche pertinentes
        search_queries_prompt = f"""Génère 3-5 requêtes de recherche Google pour répondre à:
"{question}"

Les requêtes doivent être:
- Spécifiques et ciblées
- Susceptibles de donner des résultats factuels récents (2025-2026)
- Complémentaires (couvrir différents angles)

Réponds en JSON:
{{"queries": ["query1", "query2", "query3"]}}
"""
        
        queries_result = self.think(search_queries_prompt)
        
        try:
            if isinstance(queries_result.get('analysis'), str):
                queries_data = json.loads(queries_result['analysis'])
            else:
                queries_data = queries_result
                
            search_queries = queries_data.get('queries', [question])
        except:
            search_queries = [question]
        
        print(f"📋 Recherches planifiées: {search_queries}\n")
        
        # Étape 2: Faire les recherches
        all_results = []
        for query in search_queries[:5]:  # Max 5 recherches
            print(f"🌐 Recherche: {query}")
            results = self.web_search(query, num_results=5)
            all_results.extend(results)
            time.sleep(1)  # Rate limiting
        
        print(f"\n✅ {len(all_results)} résultats trouvés\n")
        
        # Étape 3: Analyser les résultats
        sources_summary = "\n\n".join([
            f"SOURCE {i+1}:\nTitre: {r['title']}\nLien: {r['link']}\nExtrait: {r['snippet']}\nDate: {r.get('date', 'N/A')}"
            for i, r in enumerate(all_results[:20])  # Max 20 sources
        ])
        
        analysis_prompt = f"""Analyse ces résultats de recherche pour répondre à:
"{question}"

RÉSULTATS DE RECHERCHE:
{sources_summary}

Ta mission:
1. Identifier les FAITS vérifiés (présents dans plusieurs sources)
2. Identifier les SPÉCULATIONS (une seule source, ou sources douteuses)
3. Détecter les CONTRADICTIONS entre sources
4. Évaluer la FRAÎCHEUR des infos (date)
5. Donner ta CONFIANCE (1-10) sur la réponse

Réponds en JSON structuré comme demandé dans ton system prompt.
"""
        
        analysis = self.think(analysis_prompt)
        
        # Étape 4: Compiler le résultat final
        final_result = {
            "question": question,
            "timestamp": datetime.now().isoformat(),
            "search_queries": search_queries,
            "num_sources": len(all_results),
            "analysis": analysis.get("analysis", ""),
            "confidence_level": analysis.get("confidence_level", 5),
            "reasoning": analysis.get("reasoning", ""),
            "risks": analysis.get("risks", []),
            "opportunities": analysis.get("opportunities", []),
            "next_steps": analysis.get("next_steps", []),
            "sources": all_results[:10]  # Top 10 sources
        }
        
        return final_result
    
    def save_research(self, filename: str):
        """Sauvegarde l'historique de recherche"""
        output = {
            "timestamp": datetime.now().isoformat(),
            "conversation_history": self.conversation_history,
            "research_log": self.research_log
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Recherche sauvegardée: {filename}")


def main():
    """
    Exemple d'utilisation
    """
    # Configuration
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "YOUR_API_KEY_HERE")
    SERPER_API_KEY = os.getenv("SERPER_API_KEY", "YOUR_SERPER_KEY_HERE")
    
    if DEEPSEEK_API_KEY == "YOUR_API_KEY_HERE":
        print("⚠️  Configure tes API keys:")
        print("export DEEPSEEK_API_KEY='sk-xxx'")
        print("export SERPER_API_KEY='xxx'")
        print("\nSerper.dev donne 2500 recherches gratuites/mois")
        print("DeepSeek: ~$0.14 per 1M tokens")
        return
    
    # Créer l'agent
    agent = StrategicResearchAgent(
        deepseek_api_key=DEEPSEEK_API_KEY,
        serper_api_key=SERPER_API_KEY
    )
    
    # Question de test (celle qu'on a explorée aujourd'hui)
    question = "Comment un agent IA peut générer son propre capital financier from scratch en février 2026?"
    
    print("="*80)
    print("🤖 STRATEGIC RESEARCH AGENT")
    print("="*80)
    
    result = agent.research_question(question)
    
    print("\n" + "="*80)
    print("📊 RÉSULTATS")
    print("="*80)
    print(f"\nQuestion: {result['question']}")
    print(f"\nNiveau de confiance: {result['confidence_level']}/10")
    print(f"Raisonnement: {result['reasoning']}")
    print(f"\n📝 ANALYSE:\n{result['analysis']}")
    
    if result.get('risks'):
        print(f"\n⚠️  RISQUES:")
        for risk in result['risks']:
            print(f"  - {risk}")
    
    if result.get('opportunities'):
        print(f"\n✨ OPPORTUNITÉS:")
        for opp in result['opportunities']:
            print(f"  - {opp}")
    
    if result.get('next_steps'):
        print(f"\n🎯 PROCHAINES ÉTAPES:")
        for step in result['next_steps']:
            print(f"  - {step}")
    
    print(f"\n📚 Sources consultées: {result['num_sources']}")
    
    # Sauvegarder
    agent.save_research("/mnt/user-data/outputs/research_report.json")
    
    print("\n✅ Recherche terminée!")


if __name__ == "__main__":
    main()
