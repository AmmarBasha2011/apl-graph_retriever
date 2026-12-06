"""مولّد تلقائياً — مكتبة graph_retriever لـ APL.

مكتبة graph_retriever للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graph_retriever، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPH_RETRIEVER_FUNCS = {
    "جراف_ريتريفير_أنواع_نود": "graph_retriever.types.Node",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير": "graph_retriever.adapters.base.Adapter",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير_اجيت": "graph_retriever.adapters.base.Adapter.aget",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير_ادجاسينت": "graph_retriever.adapters.base.Adapter.aadjacent",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير_ادجاسينت_2": "graph_retriever.adapters.base.Adapter.adjacent",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير_اسيرتش": "graph_retriever.adapters.base.Adapter.asearch",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير_اسيرتش_ويث_يمبيدينج": "graph_retriever.adapters.base.Adapter.asearch_with_embedding",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير_جلب": "graph_retriever.adapters.base.Adapter.get",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير_سيرتش": "graph_retriever.adapters.base.Adapter.search",
    "جراف_ريتريفير_ادابتيرس_أساس_ادابتير_سيرتش_ويث_يمبيدينج": "graph_retriever.adapters.base.Adapter.search_with_embedding",
    "جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري": "graph_retriever.adapters.in_memory.InMemory",
    "جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس": "graph_retriever.adapters.in_memory.InMemoryBase",
    "جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس_اسيرتش_ويث_يمبيدينج": "graph_retriever.adapters.in_memory.InMemoryBase.asearch_with_embedding",
    "جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس_جلب": "graph_retriever.adapters.in_memory.InMemoryBase.get",
    "جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس_سيرتش": "graph_retriever.adapters.in_memory.InMemoryBase.search",
    "جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس_سيرتش_ويث_يمبيدينج": "graph_retriever.adapters.in_memory.InMemoryBase.search_with_embedding",
    "جراف_ريتريفير_ترافيرسال_اترافيرس": "graph_retriever.traversal.atraverse",
    "جراف_ريتريفير_ترافيرسال_ترافيرس": "graph_retriever.traversal.traverse",
    "جراف_ريتريفير_ستراتيجيس_أساس_ستراتيجي": "graph_retriever.strategies.base.Strategy",
    "جراف_ريتريفير_ستراتيجيس_أساس_ستراتيجي_بويلد": "graph_retriever.strategies.base.Strategy.build",
    "جراف_ريتريفير_ستراتيجيس_أساس_ستراتيجي_فيناليز_نوديس": "graph_retriever.strategies.base.Strategy.finalize_nodes",
    "جراف_ريتريفير_ستراتيجيس_أساس_ستراتيجي_يتيراتيون": "graph_retriever.strategies.base.Strategy.iteration",
    "جراف_ريتريفير_ستراتيجيس_أساس_نود_تراكير": "graph_retriever.strategies.base.NodeTracker",
    "جراف_ريتريفير_ستراتيجيس_أساس_نود_تراكير_ترافيرس": "graph_retriever.strategies.base.NodeTracker.traverse",
    "جراف_ريتريفير_ستراتيجيس_أساس_نود_تراكير_سيليكت": "graph_retriever.strategies.base.NodeTracker.select",
    "جراف_ريتريفير_ستراتيجيس_أساس_نود_تراكير_سيليكت_اند_ترافيرس": "graph_retriever.strategies.base.NodeTracker.select_and_traverse",
    "جراف_ريتريفير_ستراتيجيس_سكوريد_سكوريد": "graph_retriever.strategies.scored.Scored",
    "جراف_ريتريفير_ستراتيجيس_سكوريد_سكوريد_فيناليز_نوديس": "graph_retriever.strategies.scored.Scored.finalize_nodes",
    "جراف_ريتريفير_ستراتيجيس_سكوريد_سكوريد_يتيراتيون": "graph_retriever.strategies.scored.Scored.iteration",
    "جراف_ريتريفير_ستراتيجيس_مر_مر": "graph_retriever.strategies.mmr.Mmr",
    "جراف_ريتريفير_ستراتيجيس_مر_مر_كانديدات_يدس": "graph_retriever.strategies.mmr.Mmr.candidate_ids",
    "جراف_ريتريفير_ستراتيجيس_مر_مر_يتيراتيون": "graph_retriever.strategies.mmr.Mmr.iteration",
    "جراف_ريتريفير_ستراتيجيس_يجير_يجير": "graph_retriever.strategies.eager.Eager",
    "جراف_ريتريفير_ستراتيجيس_يجير_يجير_يتيراتيون": "graph_retriever.strategies.eager.Eager.iteration",
    "جراف_ريتريفير_كونتينت_كونتينت": "graph_retriever.content.Content",
    "جراف_ريتريفير_كونتينت_كونتينت_جديد": "graph_retriever.content.Content.new",
    "جراف_ريتريفير_وتيلس_باتشيد_باتشيد": "graph_retriever.utils.batched.batched",
    "جراف_ريتريفير_وتيلس_توب_ك_توب_ك": "graph_retriever.utils.top_k.top_k",
    "جراف_ريتريفير_وتيلس_شغّل_ين_يكسيكوتور_شغّل_ين_يكسيكوتور": "graph_retriever.utils.run_in_executor.run_in_executor",
    "جراف_ريتريفير_وتيلس_ماث_كوسين_سيميلاريتي": "graph_retriever.utils.math.cosine_similarity",
    "جراف_ريتريفير_وتيلس_ماث_كوسين_سيميلاريتي_توب_ك": "graph_retriever.utils.math.cosine_similarity_top_k",
    "جراف_ريتريفير_وتيلس_ميرج_اميرج": "graph_retriever.utils.merge.amerge",
    "جراف_ريتريفير_يدجيس_ميتاداتا_ميتاداتا_يدج_فونكتيون": "graph_retriever.edges.metadata.MetadataEdgeFunction",
    "جراف_ريتريفير_يدجيس_ميتاداتا_يد": "graph_retriever.edges.metadata.Id",
}

GRAPH_RETRIEVER_CONSTS = {
    "جراف_ريتريفير_ستراتيجيس_أساس_افتراضي_سيليكت_K": "graph_retriever.strategies.base.DEFAULT_SELECT_K",
    "جراف_ريتريفير_ستراتيجيس_مر_NEG_INF": "graph_retriever.strategies.mmr.NEG_INF",
    "جراف_ريتريفير_يدجيس_ميتاداتا_ID_MAGIC_نص": "graph_retriever.edges.metadata.ID_MAGIC_STRING",
}

IMPORT_MODULES = ['graph_retriever', 'graph_retriever.adapters.base', 'graph_retriever.adapters.in_memory', 'graph_retriever.content', 'graph_retriever.edges.metadata', 'graph_retriever.strategies.base', 'graph_retriever.strategies.eager', 'graph_retriever.strategies.mmr', 'graph_retriever.strategies.scored', 'graph_retriever.traversal', 'graph_retriever.types', 'graph_retriever.utils.batched', 'graph_retriever.utils.math', 'graph_retriever.utils.merge', 'graph_retriever.utils.run_in_executor', 'graph_retriever.utils.top_k']
IMPORT_CHECK = r"(?<![\w.])(?:graph_retriever)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPH_RETRIEVER_HELP = [
    "# graph_retriever - مكتبة graph_retriever للغة APL",
]

_GRAPH_RETRIEVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graph_retriever_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPH_RETRIEVER_CONSTS:
        return GRAPH_RETRIEVER_CONSTS[word]
    if word in GRAPH_RETRIEVER_FUNCS:
        return GRAPH_RETRIEVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPH_RETRIEVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPH_RETRIEVER_TOKEN.sub(_graph_retriever_replace, text)
