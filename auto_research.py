#!/usr/bin/env python3
"""
Auto Research Mode
Lance l'agent sur une liste de questions et sauvegarde les résultats
"""

import os
import sys
import json
import time
from datetime import datetime
from strategic_research_agent import StrategicResearchAgent


def load_questions(filename: str) -> list:
    """Charge les questions depuis un fichier texte"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            questions = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        return questions
    except FileNotFoundError:
        print(f"❌ Fichier non trouvé: {filename}")
        sys.exit(1)


def main():
    if len(sys.argv) < 2:
        print("Usage: python auto_research.py questions.txt")
        print("\nFormat du fichier questions.txt:")
        print("Une question par ligne")
        print("Lignes commençant par # = commentaires (ignorées)")
        sys.exit(1)
    
    questions_file = sys.argv[1]
    
    # Load API keys
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
    SERPER_API_KEY = os.getenv("SERPER_API_KEY")
    
    if not DEEPSEEK_API_KEY or not SERPER_API_KEY:
        print("❌ API keys manquantes")
        print("Configure:")
        print("export DEEPSEEK_API_KEY='sk-xxx'")
        print("export SERPER_API_KEY='xxx'")
        sys.exit(1)
    
    # Load questions
    questions = load_questions(questions_file)
    
    if not questions:
        print("❌ Aucune question trouvée dans le fichier")
        sys.exit(1)
    
    print("="*80)
    print("🤖 AUTO RESEARCH MODE")
    print("="*80)
    print(f"\n📋 {len(questions)} questions à traiter\n")
    
    # Create agent
    agent = StrategicResearchAgent(
        deepseek_api_key=DEEPSEEK_API_KEY,
        serper_api_key=SERPER_API_KEY
    )
    
    # Process each question
    all_results = []
    
    for i, question in enumerate(questions, 1):
        print(f"\n{'='*80}")
        print(f"Question {i}/{len(questions)}")
        print(f"{'='*80}\n")
        
        try:
            result = agent.research_question(question)
            all_results.append(result)
            
            print(f"\n✅ Question {i} traitée")
            print(f"Confiance: {result['confidence_level']}/10")
            
            # Save individual result
            filename = f"/mnt/user-data/outputs/research_{i:02d}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            print(f"💾 Sauvegardé: {filename}")
            
            # Rate limiting (éviter de spam Serper)
            if i < len(questions):
                print("\n⏳ Pause 30 secondes...")
                time.sleep(30)
            
        except Exception as e:
            print(f"❌ Erreur sur question {i}: {e}")
            all_results.append({
                "question": question,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            })
    
    # Save master report
    master_report = {
        "timestamp": datetime.now().isoformat(),
        "total_questions": len(questions),
        "results": all_results
    }
    
    master_file = "/mnt/user-data/outputs/research_master_report.json"
    with open(master_file, 'w', encoding='utf-8') as f:
        json.dump(master_report, f, indent=2, ensure_ascii=False)
    
    print("\n" + "="*80)
    print("📊 RAPPORT FINAL")
    print("="*80)
    print(f"\n✅ {len(all_results)} questions traitées")
    print(f"💾 Rapport master: {master_file}")
    
    # Summary stats
    confidence_levels = [r.get('confidence_level', 0) for r in all_results if 'error' not in r]
    if confidence_levels:
        avg_confidence = sum(confidence_levels) / len(confidence_levels)
        print(f"📈 Confiance moyenne: {avg_confidence:.1f}/10")
    
    print("\n✨ Recherche terminée!")


if __name__ == "__main__":
    main()
