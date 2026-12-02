import json
import os
import re

# 路径配置
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_PATH = os.path.join(BASE_DIR, 'char_base.json')
DETAIL_PATH = os.path.join(BASE_DIR, 'char_detail.json')
OUTPUT_PATH = os.path.join(BASE_DIR, 'preview_merged.json')  # 导出的预览文件


def clean_explanation(raw_explanations):
    """清洗单字的所有解释，只保留一句话"""
    if not raw_explanations:
        return "暂无简介。"

    # 优先找“本义”
    for raw in raw_explanations:
        if not raw: continue
        match = re.search(r'本义[：:]?\s*([^。；\n]+)', raw)
        if match:
            core_text = match.group(1).strip().strip('。，,；;()（） ')
            return f"本义：{core_text}。"

    # 没有本义，就取第一条并按标点截断
    raw = raw_explanations[0]
    raw = re.sub(r'[\(（].*?[\)）]', '', raw).strip()
    first_sentence = re.split(r'[。；;]', raw)[0].strip()
    if first_sentence:
        return first_sentence + ('。' if not first_sentence.endswith('。') else '')

    return "暂无简介。"


def process_and_preview():
    print("1. 开始读取基础数据...")
    char_dict = {}
    with open(BASE_PATH, 'r', encoding='utf-8') as f:
        for item in json.load(f):
            char_dict[item['char']] = item

    print("2. 开始读取详情数据并进行清洗合并...")
    with open(DETAIL_PATH, 'r', encoding='utf-8') as f:
        for item in json.load(f):
            char = item['char']
            if char in char_dict:
                expl_list = []
                for pron in item.get("pronunciations", []):
                    for exp in pron.get("explanations", []):
                        content = exp.get("content", "").strip()
                        if content:
                            expl_list.append(content)

                # 清洗并存为 description
                char_dict[char]['description'] = clean_explanation(expl_list)

    print(f"3. 清洗完成，准备导出。共处理 {len(char_dict)} 个汉字。")

    # 把字典转回列表，方便导出为标准的 JSON 数组
    result_list = list(char_dict.values())

    # 写入新文件
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        # indent=2 让 JSON 有换行缩进，ensure_ascii=False 保证中文正常显示
        json.dump(result_list, f, ensure_ascii=False, indent=2)

    print(f"✅ 导出成功！请打开 {OUTPUT_PATH} 查看结果。")

    # 终端随机抽 3 个字给你直观感受一下
    print("\n👀 随机抽查几个字的清洗结果：")
    sample_chars = ["一", "山", "马", "书"]
    for c in sample_chars:
        if c in char_dict:
            print(f"【{c}】 -> {char_dict[c].get('description')}")


if __name__ == '__main__':
    process_and_preview()