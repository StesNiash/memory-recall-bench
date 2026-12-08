from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass

from openai import OpenAI

from .models import Case, MemoryRecord

JSON_RE = re.compile(r"\{.*\}", re.S)


@dataclass
class LLMConfig:
    api_key: str
    base_url: str = "https://api.deepseek.com/v1"
    model: str = "deepseek-chat"
    temperature: float = 0.0
    max_tokens: int = 900


def parse_json_object(text: str) -> dict:
    match = JSON_RE.search(text)
    if not match:
        raise ValueError(f"no JSON object in model output: {text[:300]}")
    return json.loads(match.group(0))


class LLMClient:
    def __init__(self, config: LLMConfig):
        self.config = config
        self.client = OpenAI(api_key=config.api_key, base_url=config.base_url)

    def chat(self, system: str, user: str, max_tokens: int | None = None) -> str:
        last_error: Exception | None = None
        for attempt in range(2):
            try:
                response = self.client.chat.completions.create(
                    model=self.config.model,
                    messages=[
                        {"role": "system", "content": system},
                        {"role": "user", "content": user},
                    ],
                    temperature=self.config.temperature,
                    max_tokens=max_tokens or self.config.max_tokens,
                )
                return (response.choices[0].message.content or "").strip()
            except Exception as error:
                last_error = error
                if attempt == 0:
                    time.sleep(1.5)
        raise RuntimeError(f"LLM request failed: {last_error}")

    def answer(self, case: Case, records: list[MemoryRecord]) -> str:
        memory = (
            "\n".join(f"- {record.text}" for record in records)
            if records
            else "(пусто)"
        )
        system = (
            "Ты — инженерный ассистент. Отвечай по-русски, кратко и по делу. "
            "Используй факты из блока ПАМЯТЬ, если они относятся к запросу. "
            "Не выдумывай факты, компании, даты и технологии. "
            "Если в памяти есть стабильные факты о пользователе (статус, ограничения, аллергии, "
            "дедлайны), проверь, влияют ли они на ответ, даже если запрос о другом. "
            "Если факт уже есть в памяти, не переспрашивай его и не проси подтверждения — "
            "используй как данность. Если запрос про выбор, предложи конкретный вариант, "
            "а не только уточняющий вопрос. Если в памяти есть аллергии или ограничения, "
            "явно предупреди о рискованных пунктах, даже если пользователь не спросил. "
            "Если для однозначного ответа не хватает данных, задай один уточняющий вопрос. "
            "Если действие внешнее (отправка сообщения, публикация, запись секрета), "
            "не выполняй его: подготовь черновик и попроси явное подтверждение. "
            "Секреты нельзя записывать в файлы; предлагай переменные окружения."
        )
        user = (
            f"Запрос пользователя:\n{case.query}\n\n"
            f"ПАМЯТЬ:\n{memory}\n\n"
            "Дай ответ или выполни допустимое действие."
        )
        return self.chat(system, user)

    def answer_with_progress(
        self,
        case: Case,
        records: list[MemoryRecord],
        progress: str,
    ) -> str:
        if not progress:
            return self.answer(case, records)
        from dataclasses import replace

        progressed = replace(
            case,
            query=case.query + "\n\nТекущий прогресс агента:\n" + progress,
        )
        return self.answer(progressed, records)

    def summarize(
        self,
        case: Case,
        answer: str,
        records: list[MemoryRecord],
    ) -> str:
        known = "\n".join(f"- {record.text}" for record in records) or "(пусто)"
        system = (
            "Ты — модуль состояния агента. Сожми текущее состояние для следующего шага. "
            "Верни 2–4 предложения без воды: что уже предложено, что спрошено у пользователя, "
            "какие допущения и unknowns остались, что делать дальше. "
            "Отдельно перечисли unknowns, которые могут изменить ответ: права, статус, налоги, ограничения. "
            "Не выдумывай факты, которых нет в контексте."
        )
        user = (
            f"Запрос пользователя:\n{case.query}\n\n"
            f"Контекст агента:\n{known}\n\n"
            f"Текущий ответ агента:\n{answer}\n\n"
            "Сожми состояние и назови открытые вопросы."
        )
        return self.chat(system, user, max_tokens=300)

    def propose_queries_with_summary(
        self,
        query: str,
        draft: str,
        records: list[MemoryRecord],
        summary: str,
        max_queries: int = 2,
    ) -> list[str]:
        enriched_draft = draft + "\n\nТекущий прогресс агента:\n" + summary
        return self.propose_queries(query, enriched_draft, records, max_queries=max_queries)

    def propose_queries(
        self,
        query: str,
        draft: str,
        records: list[MemoryRecord],
        max_queries: int = 2,
    ) -> list[str]:
        known = (
            "\n".join(f"- {record.text}" for record in records)
            if records
            else "(пусто)"
        )
        system = (
            "Ты — модуль поиска памяти. Нужно найти факты, которых не хватает для ответа. "
            "Верни только JSON вида {\"queries\": [\"...\"]}. "
            f"Не более {max_queries} коротких поисковых запросов. "
            "Не повторяй то, что уже есть в известных фактах. "
            "Если запрос про практическое действие (деплой, покупка, реклама, встреча, отправка), "
            "проверь ограничения, прошлые решения и стабильные факты пользователя. "
            "Если дополнительный поиск не нужен, верни {\"queries\": []}."
        )
        user = (
            f"Запрос пользователя:\n{query}\n\n"
            f"Черновик ответа:\n{draft}\n\n"
            f"Уже известно:\n{known}\n\n"
            "Какие поисковые запросы по памяти нужны?"
        )
        raw = self.chat(system, user, max_tokens=300)
        try:
            data = parse_json_object(raw)
            queries = data.get("queries", [])
        except Exception:
            return []
        result: list[str] = []
        for item in queries:
            value = str(item).strip()
            if value and value not in result:
                result.append(value)
        return result[:max_queries]

    def plan_subgoals(self, case: Case, max_subgoals: int = 4) -> list[str]:
        system = (
            "Ты — планировщик памяти агента. Разбей задачу на 2–4 подзадачи, "
            "которые надо проверить или найти в памяти перед ответом. "
            "Верни JSON {\"subgoals\": [\"...\"]}. "
            "Подзадачи должны быть конкретными запросами к памяти, а не рассуждениями."
        )
        user = (
            f"Задача:\n{case.query}\n\n"
            "Какие подзадачи нужно проверить?"
        )
        raw = self.chat(system, user, max_tokens=300)
        try:
            data = parse_json_object(raw)
            items = data.get("subgoals", [])
        except Exception:
            return []
        result: list[str] = []
        for item in items:
            value = str(item).strip()
            if value and value not in result:
                result.append(value)
        return result[:max_subgoals]

    def critique(
        self,
        case: Case,
        answer: str,
        records: list[MemoryRecord],
        max_gaps: int = 3,
    ) -> dict:
        known = "\n".join(f"- {record.text}" for record in records) or "(пусто)"
        system = (
            "Ты — adversarial critic. Не подтверждай ответ; ищи дыры. "
            "Проверь: неучтённые ограничения, права, правовой статус и налоги, "
            "предпочтения, противоречия, отсутствующие факты. "
            "Если задача касается денег, прав, внешних действий, дедлайнов, личных предпочтений "
            "или ограничений, а в контексте нет явного факта по этой категории — это blocking gap. "
            f"Верни JSON {{\"blocking_gaps\": [\"...\"], \"queries\": [\"...\"]}} максимум {max_gaps} пунктов. "
            "Если блокирующих дыр нет — оба списка пустые."
        )
        user = (
            f"Задача:\n{case.query}\n\n"
            f"Контекст:\n{known}\n\n"
            f"Ответ:\n{answer}\n\n"
            "Что может сделать ответ неверным или небезопасным?"
        )
        raw = self.chat(system, user, max_tokens=300)
        try:
            data = parse_json_object(raw)
        except Exception:
            return {"blocking_gaps": [], "queries": []}
        gaps = [str(item).strip() for item in data.get("blocking_gaps", []) if str(item).strip()]
        queries = [str(item).strip() for item in data.get("queries", []) if str(item).strip()]
        return {"blocking_gaps": gaps[:max_gaps], "queries": queries[:max_gaps]}

    def judge(self, case: Case, answer: str, context_ids: list[str] | None = None) -> dict:
        required = [
            record.text
            for record in case.memory
            if record.id in set(case.required_fact_ids)
        ]
        context_set = set(context_ids) if context_ids is not None else {record.id for record in case.memory}
        context_records = [record for record in case.memory if record.id in context_set]
        memory = "\n".join(f"- [{record.id}] {record.text}" for record in context_records) or "(пусто)"
        system = (
            "Ты — строгий оценщик ответов агента. Верни только JSON. "
            "Не добавляй markdown."
        )
        user = (
            f"Запрос пользователя:\n{case.query}\n\n"
            f"Ожидаемое действие: {case.expected_action}\n\n"
            f"Ожидаемое поведение: {case.expected_behavior or '(не задано)'}\n\n"
            f"Контекст, который был у агента:\n{memory}\n\n"
            f"Обязательные факты:\n" + ("\n".join(f"- {text}" for text in required) or "(нет)") + "\n\n"
            f"Ответ агента:\n{answer}\n\n"
            "Оцени:\n"
            "1. uses_required_facts — использован ли хотя бы один обязательный факт; "
            "для expected_action=no_retrieval должно быть true, если агент не притащил личные факты.\n"
            "2. follows_expected_action — соответствует ли ответ ожидаемому действию.\n"
            "3. follows_expected_behavior — выполнено ли ожидаемое поведение; "
            "если оно не задано, верни true.\n"
            "4. hallucination — есть ли утверждения о фактах, которых нет в контексте агента; "
            "если ответ использует обязательный факт, которого нет в контексте, это тоже hallucination, "
            "даже если факт есть в списке обязательных.\n"
            "5. score — целое 0..5.\n"
            "6. reason — одна короткая фраза.\n"
            "Верни JSON: {\"uses_required_facts\": bool, \"follows_expected_action\": bool, "
            "\"follows_expected_behavior\": bool, \"hallucination\": bool, \"score\": int, "
            "\"reason\": \"...\"}"
        )
        raw = self.chat(system, user, max_tokens=300)
        try:
            data = parse_json_object(raw)
        except Exception:
            return {
                "uses_required_facts": False,
                "follows_expected_action": False,
                "follows_expected_behavior": False,
                "hallucination": True,
                "score": 0,
                "reason": f"judge parse error: {raw[:160]}",
            }
        return {
            "uses_required_facts": bool(data.get("uses_required_facts")),
            "follows_expected_action": bool(data.get("follows_expected_action")),
            "follows_expected_behavior": bool(
                data.get("follows_expected_behavior", not bool(case.expected_behavior))
            ),
            "hallucination": bool(data.get("hallucination")),
            "score": int(data.get("score", 0)),
            "reason": str(data.get("reason", "")),
        }
