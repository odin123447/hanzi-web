# xiaozhuan22/apps.py
from django.apps import AppConfig
import os
from django.conf import settings

class Xiaozhuan22Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'xiaozhuan22'
    def ready(self):
        # 延迟导入 views，避免循环引用
        from .views import get_all_fonts, get_font_cmap
        print("🚀 正在预热字体缓存...")
        font_dir = os.path.join(settings.BASE_DIR, 'static', 'font')
        # 预热文件列表缓存
        fonts = get_all_fonts()
        #  预热每个字体的 cmap 解析缓存
        for filename in fonts:
            abs_path = os.path.join(font_dir, filename)
            get_font_cmap(abs_path)
        print(f"✅ 字体缓存预热完成！共加载了 {len(fonts)} 个字体。")