# مكتبة rapidfuzz للغة APL

المطابقة الضبابية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rapidfuzz`.

## التثبيت

```
عمار مكتبة تحميل rapidfuzz
```

أو من داخل مشروعك:

```apl
استورد rapidfuzz
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rapidfuzz`، فلازم تكون متسطبة:

```
pip install rapidfuzz
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 70، الثوابت: 36).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رابيد_فازي_بروسيس_بي_كبديست` | `rapidfuzz.process_py.cpdist` | دالة |
| `رابيد_فازي_بروسيس_بي_كديست` | `rapidfuzz.process_py.cdist` | دالة |
| `رابيد_فازي_بروسيس_بي_يكستراكت` | `rapidfuzz.process_py.extract` | دالة |
| `رابيد_فازي_بروسيس_بي_يكستراكت_تكرار` | `rapidfuzz.process_py.extract_iter` | دالة |
| `رابيد_فازي_بروسيس_بي_يكستراكت_واحد` | `rapidfuzz.process_py.extractOne` | دالة |
| `رابيد_فازي_بروسيس_كب_كبديست` | `rapidfuzz.process_cpp.cpdist` | دالة |
| `رابيد_فازي_بروسيس_كب_كديست` | `rapidfuzz.process_cpp.cdist` | دالة |
| `رابيد_فازي_بروسيس_كب_يمبل_ماتريكس` | `rapidfuzz.process_cpp_impl.Matrix` | دالة |
| `رابيد_فازي_جلب_تضمين` | `rapidfuzz.get_include` | دالة |
| `رابيد_فازي_ديستانك_LC_سيق_بي_ديستانك` | `rapidfuzz.distance.LCSseq_py.distance` | دالة |
| `رابيد_فازي_ديستانك_LC_سيق_بي_سيميلاريتي` | `rapidfuzz.distance.LCSseq_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_LC_سيق_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.LCSseq_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_LC_سيق_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.LCSseq_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_LC_سيق_بي_وبكوديس` | `rapidfuzz.distance.LCSseq_py.opcodes` | دالة |
| `رابيد_فازي_ديستانك_LC_سيق_بي_يديتوبس` | `rapidfuzz.distance.LCSseq_py.editops` | دالة |
| `رابيد_فازي_ديستانك_OSA_بي_ديستانك` | `rapidfuzz.distance.OSA_py.distance` | دالة |
| `رابيد_فازي_ديستانك_OSA_بي_سيميلاريتي` | `rapidfuzz.distance.OSA_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_OSA_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.OSA_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_OSA_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.OSA_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_بريفيكس_بي_ديستانك` | `rapidfuzz.distance.Prefix_py.distance` | دالة |
| `رابيد_فازي_ديستانك_بريفيكس_بي_سيميلاريتي` | `rapidfuzz.distance.Prefix_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_بريفيكس_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.Prefix_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_بريفيكس_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.Prefix_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_بوستفيكس_بي_ديستانك` | `rapidfuzz.distance.Postfix_py.distance` | دالة |
| `رابيد_فازي_ديستانك_بوستفيكس_بي_سيميلاريتي` | `rapidfuzz.distance.Postfix_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_بوستفيكس_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.Postfix_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_بوستفيكس_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.Postfix_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_جارو_بي_ديستانك` | `rapidfuzz.distance.Jaro_py.distance` | دالة |
| `رابيد_فازي_ديستانك_جارو_بي_سيميلاريتي` | `rapidfuzz.distance.Jaro_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_جارو_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.Jaro_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_جارو_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.Jaro_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_جارو_وينكلير_بي_ديستانك` | `rapidfuzz.distance.JaroWinkler_py.distance` | دالة |
| `رابيد_فازي_ديستانك_جارو_وينكلير_بي_سيميلاريتي` | `rapidfuzz.distance.JaroWinkler_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_جارو_وينكلير_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.JaroWinkler_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_جارو_وينكلير_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.JaroWinkler_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_داميراو_ليفينشتين_بي_ديستانك` | `rapidfuzz.distance.DamerauLevenshtein_py.distance` | دالة |
| `رابيد_فازي_ديستانك_داميراو_ليفينشتين_بي_سيميلاريتي` | `rapidfuzz.distance.DamerauLevenshtein_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_داميراو_ليفينشتين_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.DamerauLevenshtein_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_داميراو_ليفينشتين_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.DamerauLevenshtein_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_ليفينشتين_بي_ديستانك` | `rapidfuzz.distance.Levenshtein_py.distance` | دالة |
| `رابيد_فازي_ديستانك_ليفينشتين_بي_سيميلاريتي` | `rapidfuzz.distance.Levenshtein_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_ليفينشتين_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.Levenshtein_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_ليفينشتين_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.Levenshtein_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_ليفينشتين_بي_وبكوديس` | `rapidfuzz.distance.Levenshtein_py.opcodes` | دالة |
| `رابيد_فازي_ديستانك_ليفينشتين_بي_يديتوبس` | `rapidfuzz.distance.Levenshtein_py.editops` | دالة |
| `رابيد_فازي_ديستانك_هامينج_بي_ديستانك` | `rapidfuzz.distance.Hamming_py.distance` | دالة |
| `رابيد_فازي_ديستانك_هامينج_بي_سيميلاريتي` | `rapidfuzz.distance.Hamming_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_هامينج_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.Hamming_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_هامينج_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.Hamming_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_هامينج_بي_وبكوديس` | `rapidfuzz.distance.Hamming_py.opcodes` | دالة |
| `رابيد_فازي_ديستانك_هامينج_بي_يديتوبس` | `rapidfuzz.distance.Hamming_py.editops` | دالة |
| `رابيد_فازي_ديستانك_ينديل_بي_ديستانك` | `rapidfuzz.distance.Indel_py.distance` | دالة |
| `رابيد_فازي_ديستانك_ينديل_بي_سيميلاريتي` | `rapidfuzz.distance.Indel_py.similarity` | دالة |
| `رابيد_فازي_ديستانك_ينديل_بي_نورماليزيد_ديستانك` | `rapidfuzz.distance.Indel_py.normalized_distance` | دالة |
| `رابيد_فازي_ديستانك_ينديل_بي_نورماليزيد_سيميلاريتي` | `rapidfuzz.distance.Indel_py.normalized_similarity` | دالة |
| `رابيد_فازي_ديستانك_ينديل_بي_وبكوديس` | `rapidfuzz.distance.Indel_py.opcodes` | دالة |
| `رابيد_فازي_ديستانك_ينديل_بي_يديتوبس` | `rapidfuzz.distance.Indel_py.editops` | دالة |
| `رابيد_فازي_فوز_بي_Q_راتيو` | `rapidfuzz.fuzz_py.QRatio` | دالة |
| `رابيد_فازي_فوز_بي_W_راتيو` | `rapidfuzz.fuzz_py.WRatio` | دالة |
| `رابيد_فازي_فوز_بي_بارتيال_توكين_راتيو` | `rapidfuzz.fuzz_py.partial_token_ratio` | دالة |
| `رابيد_فازي_فوز_بي_بارتيال_توكين_رتّب_راتيو` | `rapidfuzz.fuzz_py.partial_token_sort_ratio` | دالة |
| `رابيد_فازي_فوز_بي_بارتيال_توكين_ضبط_راتيو` | `rapidfuzz.fuzz_py.partial_token_set_ratio` | دالة |
| `رابيد_فازي_فوز_بي_بارتيال_راتيو` | `rapidfuzz.fuzz_py.partial_ratio` | دالة |
| `رابيد_فازي_فوز_بي_بارتيال_راتيو_اليجنمينت` | `rapidfuzz.fuzz_py.partial_ratio_alignment` | دالة |
| `رابيد_فازي_فوز_بي_توكين_راتيو` | `rapidfuzz.fuzz_py.token_ratio` | دالة |
| `رابيد_فازي_فوز_بي_توكين_رتّب_راتيو` | `rapidfuzz.fuzz_py.token_sort_ratio` | دالة |
| `رابيد_فازي_فوز_بي_توكين_ضبط_راتيو` | `rapidfuzz.fuzz_py.token_set_ratio` | دالة |
| `رابيد_فازي_فوز_بي_جلب_سكورير_أعلام_فوز` | `rapidfuzz.fuzz_py.get_scorer_flags_fuzz` | دالة |
| `رابيد_فازي_فوز_بي_راتيو` | `rapidfuzz.fuzz_py.ratio` | دالة |
| `رابيد_فازي_وتيلس_بي_افتراضي_بروسيس` | `rapidfuzz.utils_py.default_process` | دالة |
| `رابيد_فازي_بروسيس_AVX2` | `rapidfuzz.process.AVX2` | ثابت |
| `رابيد_فازي_بروسيس_SSE2` | `rapidfuzz.process.SSE2` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_INT16` | `rapidfuzz.process_cpp_impl.INT16` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_INT32` | `rapidfuzz.process_cpp_impl.INT32` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_INT64` | `rapidfuzz.process_cpp_impl.INT64` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_INT8` | `rapidfuzz.process_cpp_impl.INT8` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_UINT8` | `rapidfuzz.process_cpp_impl.UINT8` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_فلوت32` | `rapidfuzz.process_cpp_impl.FLOAT32` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_فلوت64` | `rapidfuzz.process_cpp_impl.FLOAT64` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_وينت16` | `rapidfuzz.process_cpp_impl.UINT16` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_وينت32` | `rapidfuzz.process_cpp_impl.UINT32` | ثابت |
| `رابيد_فازي_بروسيس_كب_يمبل_وينت64` | `rapidfuzz.process_cpp_impl.UINT64` | ثابت |
| `رابيد_فازي_ديستانك_LC_سيق_AVX2` | `rapidfuzz.distance.LCSseq.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_LC_سيق_SSE2` | `rapidfuzz.distance.LCSseq.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_OSA_AVX2` | `rapidfuzz.distance.OSA.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_OSA_SSE2` | `rapidfuzz.distance.OSA.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_بريفيكس_AVX2` | `rapidfuzz.distance.Prefix.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_بريفيكس_SSE2` | `rapidfuzz.distance.Prefix.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_بوستفيكس_AVX2` | `rapidfuzz.distance.Postfix.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_بوستفيكس_SSE2` | `rapidfuzz.distance.Postfix.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_جارو_AVX2` | `rapidfuzz.distance.Jaro.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_جارو_SSE2` | `rapidfuzz.distance.Jaro.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_جارو_وينكلير_AVX2` | `rapidfuzz.distance.JaroWinkler.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_جارو_وينكلير_SSE2` | `rapidfuzz.distance.JaroWinkler.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_داميراو_ليفينشتين_AVX2` | `rapidfuzz.distance.DamerauLevenshtein.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_داميراو_ليفينشتين_SSE2` | `rapidfuzz.distance.DamerauLevenshtein.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_ليفينشتين_AVX2` | `rapidfuzz.distance.Levenshtein.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_ليفينشتين_SSE2` | `rapidfuzz.distance.Levenshtein.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_هامينج_AVX2` | `rapidfuzz.distance.Hamming.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_هامينج_SSE2` | `rapidfuzz.distance.Hamming.SSE2` | ثابت |
| `رابيد_فازي_ديستانك_ينديل_AVX2` | `rapidfuzz.distance.Indel.AVX2` | ثابت |
| `رابيد_فازي_ديستانك_ينديل_SSE2` | `rapidfuzz.distance.Indel.SSE2` | ثابت |
| `رابيد_فازي_فوز_AVX2` | `rapidfuzz.fuzz.AVX2` | ثابت |
| `رابيد_فازي_فوز_SSE2` | `rapidfuzz.fuzz.SSE2` | ثابت |
| `رابيد_فازي_وتيلس_AVX2` | `rapidfuzz.utils.AVX2` | ثابت |
| `رابيد_فازي_وتيلس_SSE2` | `rapidfuzz.utils.SSE2` | ثابت |
