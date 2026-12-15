#!/usr/bin/env python3
"""Yaar Brain — agent ka apna trained brain. Koi API, koi internet nahi.
Naive Bayes intent classifier (scratch se) + yaad (memory) + khud seekhna.
Har nayi seekh brain.json me save hoti hai, agli baar agent aur samajhdar."""
import json, math, re
from pathlib import Path
BRAIN_FILE = Path(__file__).with_name("brain.json")

def tok(s): return re.findall(r"[a-z0-9:\\.]+", s.lower())

class Brain:
    def __init__(self):
        self.d = json.loads(BRAIN_FILE.read_text(encoding="utf-8")) if BRAIN_FILE.exists() else \
            {"counts": {}, "totals": {}, "docs": {}, "vocab": [], "memory": {}, "stats": {}, "lessons": []}
    def save(self): BRAIN_FILE.write_text(json.dumps(self.d, ensure_ascii=False), encoding="utf-8")
    def predict(self, text):
        """Task ka intent batao: info/open/web/screenshot/ls/shell/click/type/learn/recall"""
        total_docs = sum(self.d["docs"].values()) or 1
        best, best_score = None, -1e18
        for intent, doc_count in self.d["docs"].items():
            score = math.log(doc_count / total_docs)
            for w in tok(text):
                score += math.log((self.d["counts"][intent].get(w, 0) + 1) /
                                   (self.d["totals"][intent] + len(self.d["vocab"])))
            if score > best_score: best, best_score = intent, score
        return best
    def learn_example(self, text, intent):
        """Online training: naya example seekho, brain turant update."""
        self.d["docs"][intent] = self.d["docs"].get(intent, 0) + 1
        self.d["counts"].setdefault(intent, {})
        for w in tok(text):
            self.d["counts"][intent][w] = self.d["counts"][intent].get(w, 0) + 1
            self.d["totals"][intent] = self.d["totals"].get(intent, 0) + 1
            if w not in self.d["vocab"]: self.d["vocab"].append(w)
        self.d["lessons"].append({"text": text, "intent": intent}); self.save()
    def remember(self, key, value):
        self.d["memory"][key.lower()] = value; self.save()
        return f"Yaad kar liya: {key} = {value}"
    def recall(self, key=""):
        if key and key.lower() in self.d["memory"]:
            return f"{key} = {self.d['memory'][key.lower()]}"
        if not self.d["memory"]: return "Abhi kuch yaad nahi hai. Bolo: yaad karo mera naam Harshdeep"
        return "\n".join(f"{k} = {v}" for k, v in self.d["memory"].items())
    def note_result(self, intent, ok):
        s = self.d["stats"].setdefault(intent, {"ok": 0, "fail": 0})
        s["ok" if ok else "fail"] += 1; self.save()
    def report(self):
        return (f"Brain: {sum(self.d['docs'].values())} trained examples, "
                f"{len(self.d['vocab'])} shabdon ki vocabulary, "
                f"{len(self.d['memory'])} yaadein, {len(self.d['lessons'])} khud seekhe lessons, "
                f"test accuracy {self.d.get('test_accuracy', 0)*100:.0f}% (training variations par)")
