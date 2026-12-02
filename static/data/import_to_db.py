import json
import os
import pymysql

# ================= 1. 修改这里的数据库配置 =================
DB_CONFIG = {
    'host': '127.0.0.1',
    'port': 3306,
    'user': 'root',
    'password': '123456',
    'database': 'hanzi_db',
    'charset': 'utf8mb4'
}

# 获取当前脚本所在目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(BASE_DIR, 'preview_merged.json')

def import_data():
    if not os.path.exists(JSON_PATH):
        print(f"❌ 找不到文件：{JSON_PATH}，请先运行清洗脚本！")
        return

    print("⏳ 正在读取 preview_merged.json ...")
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        data_list = json.load(f)

    print(f"✅ 读取成功，共 {len(data_list)} 条数据。准备连接数据库...")

    # 连接数据库
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
    except Exception as e:
        print(f"❌ 数据库连接失败，请检查账号密码！错误信息：{e}")
        return

    # 准备要插入的数据
    values = []
    for item in data_list:
        values.append((
            item.get("char"),
            item.get("index", 0),
            item.get("strokes", 0),
            item.get("radicals", ""),
            item.get("frequency", 0),
            item.get("structure", ""),
            # pinyin 是列表，必须转成 JSON 字符串才能存进 MySQL 的 JSON 字段
            json.dumps(item.get("pinyin", []), ensure_ascii=False),
            # description 是纯字符串，直接传即可
            item.get("description", "暂无简介。")
        ))

    # 注意：这里的表名是 'char_info'，因为你在 models.py 的 Meta 里指定了 db_table
    # 字段名 index 是 MySQL 关键字，必须加反引号 `
    sql = """
          INSERT IGNORE INTO char_info 
            (`char`, `index`, strokes, radicals, frequency, structure, pinyin, description) 
            VALUES ( %s, %s, %s, %s, %s, %s, %s, %s ) 
          """

    print("🚀 正在写入数据库，请稍候...")
    try:
        # 批量执行，速度极快
        cursor.executemany(sql, values)
        conn.commit()
        print(f"🎉 导入完成！成功插入 {cursor.rowcount} 条记录。")
    except Exception as e:
        conn.rollback()
        print(f"❌ 导入失败！错误信息：{e}")
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    import_data()