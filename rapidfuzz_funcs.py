"""مولّد تلقائياً — مكتبة rapidfuzz لـ APL.

المطابقة الضبابية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rapidfuzz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAPIDFUZZ_FUNCS = {
    "رابيد_فازي_بروسيس_بي_كبديست": "rapidfuzz.process_py.cpdist",
    "رابيد_فازي_بروسيس_بي_كديست": "rapidfuzz.process_py.cdist",
    "رابيد_فازي_بروسيس_بي_يكستراكت": "rapidfuzz.process_py.extract",
    "رابيد_فازي_بروسيس_بي_يكستراكت_تكرار": "rapidfuzz.process_py.extract_iter",
    "رابيد_فازي_بروسيس_بي_يكستراكت_واحد": "rapidfuzz.process_py.extractOne",
    "رابيد_فازي_بروسيس_كب_كبديست": "rapidfuzz.process_cpp.cpdist",
    "رابيد_فازي_بروسيس_كب_كديست": "rapidfuzz.process_cpp.cdist",
    "رابيد_فازي_بروسيس_كب_يمبل_ماتريكس": "rapidfuzz.process_cpp_impl.Matrix",
    "رابيد_فازي_جلب_تضمين": "rapidfuzz.get_include",
    "رابيد_فازي_ديستانك_LC_سيق_بي_ديستانك": "rapidfuzz.distance.LCSseq_py.distance",
    "رابيد_فازي_ديستانك_LC_سيق_بي_سيميلاريتي": "rapidfuzz.distance.LCSseq_py.similarity",
    "رابيد_فازي_ديستانك_LC_سيق_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.LCSseq_py.normalized_distance",
    "رابيد_فازي_ديستانك_LC_سيق_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.LCSseq_py.normalized_similarity",
    "رابيد_فازي_ديستانك_LC_سيق_بي_وبكوديس": "rapidfuzz.distance.LCSseq_py.opcodes",
    "رابيد_فازي_ديستانك_LC_سيق_بي_يديتوبس": "rapidfuzz.distance.LCSseq_py.editops",
    "رابيد_فازي_ديستانك_OSA_بي_ديستانك": "rapidfuzz.distance.OSA_py.distance",
    "رابيد_فازي_ديستانك_OSA_بي_سيميلاريتي": "rapidfuzz.distance.OSA_py.similarity",
    "رابيد_فازي_ديستانك_OSA_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.OSA_py.normalized_distance",
    "رابيد_فازي_ديستانك_OSA_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.OSA_py.normalized_similarity",
    "رابيد_فازي_ديستانك_بريفيكس_بي_ديستانك": "rapidfuzz.distance.Prefix_py.distance",
    "رابيد_فازي_ديستانك_بريفيكس_بي_سيميلاريتي": "rapidfuzz.distance.Prefix_py.similarity",
    "رابيد_فازي_ديستانك_بريفيكس_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.Prefix_py.normalized_distance",
    "رابيد_فازي_ديستانك_بريفيكس_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.Prefix_py.normalized_similarity",
    "رابيد_فازي_ديستانك_بوستفيكس_بي_ديستانك": "rapidfuzz.distance.Postfix_py.distance",
    "رابيد_فازي_ديستانك_بوستفيكس_بي_سيميلاريتي": "rapidfuzz.distance.Postfix_py.similarity",
    "رابيد_فازي_ديستانك_بوستفيكس_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.Postfix_py.normalized_distance",
    "رابيد_فازي_ديستانك_بوستفيكس_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.Postfix_py.normalized_similarity",
    "رابيد_فازي_ديستانك_جارو_بي_ديستانك": "rapidfuzz.distance.Jaro_py.distance",
    "رابيد_فازي_ديستانك_جارو_بي_سيميلاريتي": "rapidfuzz.distance.Jaro_py.similarity",
    "رابيد_فازي_ديستانك_جارو_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.Jaro_py.normalized_distance",
    "رابيد_فازي_ديستانك_جارو_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.Jaro_py.normalized_similarity",
    "رابيد_فازي_ديستانك_جارو_وينكلير_بي_ديستانك": "rapidfuzz.distance.JaroWinkler_py.distance",
    "رابيد_فازي_ديستانك_جارو_وينكلير_بي_سيميلاريتي": "rapidfuzz.distance.JaroWinkler_py.similarity",
    "رابيد_فازي_ديستانك_جارو_وينكلير_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.JaroWinkler_py.normalized_distance",
    "رابيد_فازي_ديستانك_جارو_وينكلير_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.JaroWinkler_py.normalized_similarity",
    "رابيد_فازي_ديستانك_داميراو_ليفينشتين_بي_ديستانك": "rapidfuzz.distance.DamerauLevenshtein_py.distance",
    "رابيد_فازي_ديستانك_داميراو_ليفينشتين_بي_سيميلاريتي": "rapidfuzz.distance.DamerauLevenshtein_py.similarity",
    "رابيد_فازي_ديستانك_داميراو_ليفينشتين_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.DamerauLevenshtein_py.normalized_distance",
    "رابيد_فازي_ديستانك_داميراو_ليفينشتين_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.DamerauLevenshtein_py.normalized_similarity",
    "رابيد_فازي_ديستانك_ليفينشتين_بي_ديستانك": "rapidfuzz.distance.Levenshtein_py.distance",
    "رابيد_فازي_ديستانك_ليفينشتين_بي_سيميلاريتي": "rapidfuzz.distance.Levenshtein_py.similarity",
    "رابيد_فازي_ديستانك_ليفينشتين_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.Levenshtein_py.normalized_distance",
    "رابيد_فازي_ديستانك_ليفينشتين_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.Levenshtein_py.normalized_similarity",
    "رابيد_فازي_ديستانك_ليفينشتين_بي_وبكوديس": "rapidfuzz.distance.Levenshtein_py.opcodes",
    "رابيد_فازي_ديستانك_ليفينشتين_بي_يديتوبس": "rapidfuzz.distance.Levenshtein_py.editops",
    "رابيد_فازي_ديستانك_هامينج_بي_ديستانك": "rapidfuzz.distance.Hamming_py.distance",
    "رابيد_فازي_ديستانك_هامينج_بي_سيميلاريتي": "rapidfuzz.distance.Hamming_py.similarity",
    "رابيد_فازي_ديستانك_هامينج_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.Hamming_py.normalized_distance",
    "رابيد_فازي_ديستانك_هامينج_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.Hamming_py.normalized_similarity",
    "رابيد_فازي_ديستانك_هامينج_بي_وبكوديس": "rapidfuzz.distance.Hamming_py.opcodes",
    "رابيد_فازي_ديستانك_هامينج_بي_يديتوبس": "rapidfuzz.distance.Hamming_py.editops",
    "رابيد_فازي_ديستانك_ينديل_بي_ديستانك": "rapidfuzz.distance.Indel_py.distance",
    "رابيد_فازي_ديستانك_ينديل_بي_سيميلاريتي": "rapidfuzz.distance.Indel_py.similarity",
    "رابيد_فازي_ديستانك_ينديل_بي_نورماليزيد_ديستانك": "rapidfuzz.distance.Indel_py.normalized_distance",
    "رابيد_فازي_ديستانك_ينديل_بي_نورماليزيد_سيميلاريتي": "rapidfuzz.distance.Indel_py.normalized_similarity",
    "رابيد_فازي_ديستانك_ينديل_بي_وبكوديس": "rapidfuzz.distance.Indel_py.opcodes",
    "رابيد_فازي_ديستانك_ينديل_بي_يديتوبس": "rapidfuzz.distance.Indel_py.editops",
    "رابيد_فازي_فوز_بي_Q_راتيو": "rapidfuzz.fuzz_py.QRatio",
    "رابيد_فازي_فوز_بي_W_راتيو": "rapidfuzz.fuzz_py.WRatio",
    "رابيد_فازي_فوز_بي_بارتيال_توكين_راتيو": "rapidfuzz.fuzz_py.partial_token_ratio",
    "رابيد_فازي_فوز_بي_بارتيال_توكين_رتّب_راتيو": "rapidfuzz.fuzz_py.partial_token_sort_ratio",
    "رابيد_فازي_فوز_بي_بارتيال_توكين_ضبط_راتيو": "rapidfuzz.fuzz_py.partial_token_set_ratio",
    "رابيد_فازي_فوز_بي_بارتيال_راتيو": "rapidfuzz.fuzz_py.partial_ratio",
    "رابيد_فازي_فوز_بي_بارتيال_راتيو_اليجنمينت": "rapidfuzz.fuzz_py.partial_ratio_alignment",
    "رابيد_فازي_فوز_بي_توكين_راتيو": "rapidfuzz.fuzz_py.token_ratio",
    "رابيد_فازي_فوز_بي_توكين_رتّب_راتيو": "rapidfuzz.fuzz_py.token_sort_ratio",
    "رابيد_فازي_فوز_بي_توكين_ضبط_راتيو": "rapidfuzz.fuzz_py.token_set_ratio",
    "رابيد_فازي_فوز_بي_جلب_سكورير_أعلام_فوز": "rapidfuzz.fuzz_py.get_scorer_flags_fuzz",
    "رابيد_فازي_فوز_بي_راتيو": "rapidfuzz.fuzz_py.ratio",
    "رابيد_فازي_وتيلس_بي_افتراضي_بروسيس": "rapidfuzz.utils_py.default_process",
}

RAPIDFUZZ_CONSTS = {
    "رابيد_فازي_بروسيس_AVX2": "rapidfuzz.process.AVX2",
    "رابيد_فازي_بروسيس_SSE2": "rapidfuzz.process.SSE2",
    "رابيد_فازي_بروسيس_كب_يمبل_INT16": "rapidfuzz.process_cpp_impl.INT16",
    "رابيد_فازي_بروسيس_كب_يمبل_INT32": "rapidfuzz.process_cpp_impl.INT32",
    "رابيد_فازي_بروسيس_كب_يمبل_INT64": "rapidfuzz.process_cpp_impl.INT64",
    "رابيد_فازي_بروسيس_كب_يمبل_INT8": "rapidfuzz.process_cpp_impl.INT8",
    "رابيد_فازي_بروسيس_كب_يمبل_UINT8": "rapidfuzz.process_cpp_impl.UINT8",
    "رابيد_فازي_بروسيس_كب_يمبل_فلوت32": "rapidfuzz.process_cpp_impl.FLOAT32",
    "رابيد_فازي_بروسيس_كب_يمبل_فلوت64": "rapidfuzz.process_cpp_impl.FLOAT64",
    "رابيد_فازي_بروسيس_كب_يمبل_وينت16": "rapidfuzz.process_cpp_impl.UINT16",
    "رابيد_فازي_بروسيس_كب_يمبل_وينت32": "rapidfuzz.process_cpp_impl.UINT32",
    "رابيد_فازي_بروسيس_كب_يمبل_وينت64": "rapidfuzz.process_cpp_impl.UINT64",
    "رابيد_فازي_ديستانك_LC_سيق_AVX2": "rapidfuzz.distance.LCSseq.AVX2",
    "رابيد_فازي_ديستانك_LC_سيق_SSE2": "rapidfuzz.distance.LCSseq.SSE2",
    "رابيد_فازي_ديستانك_OSA_AVX2": "rapidfuzz.distance.OSA.AVX2",
    "رابيد_فازي_ديستانك_OSA_SSE2": "rapidfuzz.distance.OSA.SSE2",
    "رابيد_فازي_ديستانك_بريفيكس_AVX2": "rapidfuzz.distance.Prefix.AVX2",
    "رابيد_فازي_ديستانك_بريفيكس_SSE2": "rapidfuzz.distance.Prefix.SSE2",
    "رابيد_فازي_ديستانك_بوستفيكس_AVX2": "rapidfuzz.distance.Postfix.AVX2",
    "رابيد_فازي_ديستانك_بوستفيكس_SSE2": "rapidfuzz.distance.Postfix.SSE2",
    "رابيد_فازي_ديستانك_جارو_AVX2": "rapidfuzz.distance.Jaro.AVX2",
    "رابيد_فازي_ديستانك_جارو_SSE2": "rapidfuzz.distance.Jaro.SSE2",
    "رابيد_فازي_ديستانك_جارو_وينكلير_AVX2": "rapidfuzz.distance.JaroWinkler.AVX2",
    "رابيد_فازي_ديستانك_جارو_وينكلير_SSE2": "rapidfuzz.distance.JaroWinkler.SSE2",
    "رابيد_فازي_ديستانك_داميراو_ليفينشتين_AVX2": "rapidfuzz.distance.DamerauLevenshtein.AVX2",
    "رابيد_فازي_ديستانك_داميراو_ليفينشتين_SSE2": "rapidfuzz.distance.DamerauLevenshtein.SSE2",
    "رابيد_فازي_ديستانك_ليفينشتين_AVX2": "rapidfuzz.distance.Levenshtein.AVX2",
    "رابيد_فازي_ديستانك_ليفينشتين_SSE2": "rapidfuzz.distance.Levenshtein.SSE2",
    "رابيد_فازي_ديستانك_هامينج_AVX2": "rapidfuzz.distance.Hamming.AVX2",
    "رابيد_فازي_ديستانك_هامينج_SSE2": "rapidfuzz.distance.Hamming.SSE2",
    "رابيد_فازي_ديستانك_ينديل_AVX2": "rapidfuzz.distance.Indel.AVX2",
    "رابيد_فازي_ديستانك_ينديل_SSE2": "rapidfuzz.distance.Indel.SSE2",
    "رابيد_فازي_فوز_AVX2": "rapidfuzz.fuzz.AVX2",
    "رابيد_فازي_فوز_SSE2": "rapidfuzz.fuzz.SSE2",
    "رابيد_فازي_وتيلس_AVX2": "rapidfuzz.utils.AVX2",
    "رابيد_فازي_وتيلس_SSE2": "rapidfuzz.utils.SSE2",
}

IMPORT_MODULES = ['rapidfuzz', 'rapidfuzz.distance.DamerauLevenshtein', 'rapidfuzz.distance.DamerauLevenshtein_py', 'rapidfuzz.distance.Hamming', 'rapidfuzz.distance.Hamming_py', 'rapidfuzz.distance.Indel', 'rapidfuzz.distance.Indel_py', 'rapidfuzz.distance.Jaro', 'rapidfuzz.distance.JaroWinkler', 'rapidfuzz.distance.JaroWinkler_py', 'rapidfuzz.distance.Jaro_py', 'rapidfuzz.distance.LCSseq', 'rapidfuzz.distance.LCSseq_py', 'rapidfuzz.distance.Levenshtein', 'rapidfuzz.distance.Levenshtein_py', 'rapidfuzz.distance.OSA', 'rapidfuzz.distance.OSA_py', 'rapidfuzz.distance.Postfix', 'rapidfuzz.distance.Postfix_py', 'rapidfuzz.distance.Prefix', 'rapidfuzz.distance.Prefix_py', 'rapidfuzz.fuzz', 'rapidfuzz.fuzz_py', 'rapidfuzz.process', 'rapidfuzz.process_cpp', 'rapidfuzz.process_cpp_impl', 'rapidfuzz.process_py', 'rapidfuzz.utils', 'rapidfuzz.utils_py']
IMPORT_CHECK = r"(?<![\w.])(?:rapidfuzz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAPIDFUZZ_HELP = [
    "# rapidfuzz - المطابقة الضبابية",
]

_RAPIDFUZZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rapidfuzz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAPIDFUZZ_CONSTS:
        return RAPIDFUZZ_CONSTS[word]
    if word in RAPIDFUZZ_FUNCS:
        return RAPIDFUZZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAPIDFUZZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAPIDFUZZ_TOKEN.sub(_rapidfuzz_replace, text)
