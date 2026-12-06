# مكتبة graph_retriever للغة APL

مكتبة graph_retriever للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `graph_retriever`.

## التثبيت

```
عمار مكتبة تحميل graph_retriever
```

أو من داخل مشروعك:

```apl
استورد graph_retriever
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `graph_retriever`، فلازم تكون متسطبة:

```
pip install graph-retriever
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 44، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جراف_ريتريفير_أنواع_نود` | `graph_retriever.types.Node` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير` | `graph_retriever.adapters.base.Adapter` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير_اجيت` | `graph_retriever.adapters.base.Adapter.aget` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير_ادجاسينت` | `graph_retriever.adapters.base.Adapter.aadjacent` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير_ادجاسينت_2` | `graph_retriever.adapters.base.Adapter.adjacent` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير_اسيرتش` | `graph_retriever.adapters.base.Adapter.asearch` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير_اسيرتش_ويث_يمبيدينج` | `graph_retriever.adapters.base.Adapter.asearch_with_embedding` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير_جلب` | `graph_retriever.adapters.base.Adapter.get` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير_سيرتش` | `graph_retriever.adapters.base.Adapter.search` | دالة |
| `جراف_ريتريفير_ادابتيرس_أساس_ادابتير_سيرتش_ويث_يمبيدينج` | `graph_retriever.adapters.base.Adapter.search_with_embedding` | دالة |
| `جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري` | `graph_retriever.adapters.in_memory.InMemory` | دالة |
| `جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس` | `graph_retriever.adapters.in_memory.InMemoryBase` | دالة |
| `جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس_اسيرتش_ويث_يمبيدينج` | `graph_retriever.adapters.in_memory.InMemoryBase.asearch_with_embedding` | دالة |
| `جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس_جلب` | `graph_retriever.adapters.in_memory.InMemoryBase.get` | دالة |
| `جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس_سيرتش` | `graph_retriever.adapters.in_memory.InMemoryBase.search` | دالة |
| `جراف_ريتريفير_ادابتيرس_ين_ميموري_ين_ميموري_أساس_سيرتش_ويث_يمبيدينج` | `graph_retriever.adapters.in_memory.InMemoryBase.search_with_embedding` | دالة |
| `جراف_ريتريفير_ترافيرسال_اترافيرس` | `graph_retriever.traversal.atraverse` | دالة |
| `جراف_ريتريفير_ترافيرسال_ترافيرس` | `graph_retriever.traversal.traverse` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_ستراتيجي` | `graph_retriever.strategies.base.Strategy` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_ستراتيجي_بويلد` | `graph_retriever.strategies.base.Strategy.build` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_ستراتيجي_فيناليز_نوديس` | `graph_retriever.strategies.base.Strategy.finalize_nodes` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_ستراتيجي_يتيراتيون` | `graph_retriever.strategies.base.Strategy.iteration` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_نود_تراكير` | `graph_retriever.strategies.base.NodeTracker` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_نود_تراكير_ترافيرس` | `graph_retriever.strategies.base.NodeTracker.traverse` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_نود_تراكير_سيليكت` | `graph_retriever.strategies.base.NodeTracker.select` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_نود_تراكير_سيليكت_اند_ترافيرس` | `graph_retriever.strategies.base.NodeTracker.select_and_traverse` | دالة |
| `جراف_ريتريفير_ستراتيجيس_سكوريد_سكوريد` | `graph_retriever.strategies.scored.Scored` | دالة |
| `جراف_ريتريفير_ستراتيجيس_سكوريد_سكوريد_فيناليز_نوديس` | `graph_retriever.strategies.scored.Scored.finalize_nodes` | دالة |
| `جراف_ريتريفير_ستراتيجيس_سكوريد_سكوريد_يتيراتيون` | `graph_retriever.strategies.scored.Scored.iteration` | دالة |
| `جراف_ريتريفير_ستراتيجيس_مر_مر` | `graph_retriever.strategies.mmr.Mmr` | دالة |
| `جراف_ريتريفير_ستراتيجيس_مر_مر_كانديدات_يدس` | `graph_retriever.strategies.mmr.Mmr.candidate_ids` | دالة |
| `جراف_ريتريفير_ستراتيجيس_مر_مر_يتيراتيون` | `graph_retriever.strategies.mmr.Mmr.iteration` | دالة |
| `جراف_ريتريفير_ستراتيجيس_يجير_يجير` | `graph_retriever.strategies.eager.Eager` | دالة |
| `جراف_ريتريفير_ستراتيجيس_يجير_يجير_يتيراتيون` | `graph_retriever.strategies.eager.Eager.iteration` | دالة |
| `جراف_ريتريفير_كونتينت_كونتينت` | `graph_retriever.content.Content` | دالة |
| `جراف_ريتريفير_كونتينت_كونتينت_جديد` | `graph_retriever.content.Content.new` | دالة |
| `جراف_ريتريفير_وتيلس_باتشيد_باتشيد` | `graph_retriever.utils.batched.batched` | دالة |
| `جراف_ريتريفير_وتيلس_توب_ك_توب_ك` | `graph_retriever.utils.top_k.top_k` | دالة |
| `جراف_ريتريفير_وتيلس_شغّل_ين_يكسيكوتور_شغّل_ين_يكسيكوتور` | `graph_retriever.utils.run_in_executor.run_in_executor` | دالة |
| `جراف_ريتريفير_وتيلس_ماث_كوسين_سيميلاريتي` | `graph_retriever.utils.math.cosine_similarity` | دالة |
| `جراف_ريتريفير_وتيلس_ماث_كوسين_سيميلاريتي_توب_ك` | `graph_retriever.utils.math.cosine_similarity_top_k` | دالة |
| `جراف_ريتريفير_وتيلس_ميرج_اميرج` | `graph_retriever.utils.merge.amerge` | دالة |
| `جراف_ريتريفير_يدجيس_ميتاداتا_ميتاداتا_يدج_فونكتيون` | `graph_retriever.edges.metadata.MetadataEdgeFunction` | دالة |
| `جراف_ريتريفير_يدجيس_ميتاداتا_يد` | `graph_retriever.edges.metadata.Id` | دالة |
| `جراف_ريتريفير_ستراتيجيس_أساس_افتراضي_سيليكت_K` | `graph_retriever.strategies.base.DEFAULT_SELECT_K` | ثابت |
| `جراف_ريتريفير_ستراتيجيس_مر_NEG_INF` | `graph_retriever.strategies.mmr.NEG_INF` | ثابت |
| `جراف_ريتريفير_يدجيس_ميتاداتا_ID_MAGIC_نص` | `graph_retriever.edges.metadata.ID_MAGIC_STRING` | ثابت |
