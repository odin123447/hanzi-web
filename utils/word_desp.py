from xiaozhuan22.models import CharInfo

_WORD_DES_CACHE = None


def _load_from_db():
    global _WORD_DES_CACHE
    if _WORD_DES_CACHE is not None:
        return _WORD_DES_CACHE

    print("⏳ 正在从 MySQL 加载汉字数据...")
    base_dict = {}
    all_data = CharInfo.objects.all()

    for item in all_data:
        pinyin_str = ", ".join(item.pinyin) if isinstance(item.pinyin, list) else str(item.pinyin)
        base_dict[item.char] = {
            "char": item.char,
            "strokes": item.strokes if item.strokes else "—",
            "radicals": item.radicals if item.radicals else "—",
            "pinyin": pinyin_str,
            "description": item.description  # 直接拿现成的
        }

    _WORD_DES_CACHE = base_dict
    print(f"✅ 汉字数据加载完成，共 {len(_WORD_DES_CACHE)} 条！")
    return _WORD_DES_CACHE


def get_word_des(char):
    word_dict = _load_from_db()
    return word_dict.get(char, {})

# 删掉了get_clean_description