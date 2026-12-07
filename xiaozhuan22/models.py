from django.db import models

# Create your models here.
class History(models.Model):
    char = models.CharField(max_length=10, verbose_name="查询汉字")
    info = models.CharField(max_length=300, verbose_name="字形信息")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="查询时间")
    session_key = models.CharField(max_length=40, null=True, blank=True, verbose_name="用户会话标识")

    class Meta:
        verbose_name = "小篆查询记录"

class CharInfo(models.Model):
    char = models.CharField(max_length=32, unique=True, db_index=True, verbose_name="汉字")
    index = models.IntegerField(default=0, verbose_name="序号")
    strokes = models.IntegerField(default=0, verbose_name="笔画数")
    radicals = models.CharField(max_length=20, blank=True, null=True, verbose_name="部首")
    frequency = models.IntegerField(default=0, verbose_name="频率")
    structure = models.CharField(max_length=20, blank=True, null=True, verbose_name="结构")
    # 基础拼音列表
    pinyin = models.JSONField(default=list, verbose_name="拼音列表")
    description = models.TextField(blank=True, default="暂无简介。", verbose_name="字义简介")

    class Meta:
        db_table = 'char_info'
        verbose_name = '汉字信息'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.char


class SpeechClip(models.Model):
    token = models.CharField(max_length=32, unique=True, verbose_name="朗读标识")
    text = models.TextField(verbose_name="朗读文本")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "朗读文本"