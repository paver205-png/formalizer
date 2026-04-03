import spacy

# 1. Инициализация лингвистического движка
try:
    nlp = spacy.load("en_core_web_sm")
except:
    # Если модель не скачана, выводим подсказку
    print("❌ ОШИБКА: Модель spacy не найдена. Запустите в терминале: python -m spacy download en_core_web_sm")

# 2. Стоп-слова (вспомогательные глаголы, которые не являются 'событиями')
STOP_VERBS = {
    "be", "was", "were", "is", "am", "are", "been", "being", 
    "have", "has", "had", "do", "does", "did", "can", "could", "should", "would"
}

def get_agent_fixed(token, last_sub):
    """
    Детерминированный поиск субъекта (агента) действия.
    Использует синтаксические связи spaCy.
    """
    # А. Поиск прямого подлежащего (nsubj)
    for child in token.children:
        if child.dep_ in ["nsubj", "nsubjpass"]:
            return child.text.lower(), child.text.lower()
    
    # Б. Наследование для зависимых глаголов (инфинитивы 'to' или причастия 'ing')
    # Идем вверх по дереву зависимостей на 3 уровня
    is_dependent = any(c.text.lower() == "to" for c in token.children) or token.tag_ == "VBG"
    if is_dependent:
        curr = token.head
        for _ in range(3): 
            for c in curr.children:
                if c.dep_ in ["nsubj", "nsubjpass"]:
                    return c.text.lower(), last_sub
            if curr == curr.head: break
            curr = curr.head
            
    # В. Если ничего не нашли - возвращаем текущий контекст
    return last_sub, last_sub

def run_formalizer(text: str) -> dict:
    """
    Основная функция трансформации текста в структуру событий.
    """
    doc = nlp(text)
    events = []
    # Считаем количество реальных предложений
    sentences = list(doc.sents)
    sentence_count = len(sentences)
    
    for sent in sentences:
        last_sub = "unknown"
        for token in sent:
            # Условие: это глагол, он не вспомогательный и длиннее 1 буквы
            if token.pos_ == "VERB" and token.lemma_ not in STOP_VERBS and len(token.text) > 1:
                agent, last_sub = get_agent_fixed(token, last_sub)
                events.append({
                    "action": token.lemma_,
                    "agent": agent
                })
                
    # --- ЛОГИКА ОПРЕДЕЛЕНИЯ ГРАНИЦ (v12.1) ---
    # Считаем "плотность событий". 
    # Если событий меньше, чем 60% от количества предложений, считаем текст "декларативным".
    if sentence_count > 0:
        density = len(events) / sentence_count
        doc_type = "narrative" if density >= 0.6 else "declarative"
    else:
        doc_type = "unknown"

    return {
        "type": doc_type,
        "stats": {
            "sentences": sentence_count, 
            "events": len(events)
        },
        "events": events
    }