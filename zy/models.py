from django.db import models


class User(models.Model):
    email = models.EmailField(
        verbose_name="邮箱",
        max_length=255,
        unique=True
    )

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = '邮箱'
        verbose_name_plural = verbose_name


class zy(models.Model):
    zy_name = models.CharField(
        verbose_name="名称",
        max_length=255
    )
    by_name = models.CharField(
        verbose_name="别名",
        max_length=255,
        null=True
    )
    Production_Time = models.CharField(
        verbose_name="产新时间",
        max_length=255
    )
    Areas = models.CharField(
        verbose_name="产地",
        max_length=255
    )

    def __str__(self):
        return self.zy_name

    class Meta:
        verbose_name = "中药基本信息"
        verbose_name_plural = verbose_name


class zy_price(models.Model):
    zy_name = models.CharField(
        verbose_name="名称",
        max_length=255
    )
    Market = models.CharField(
        verbose_name="市场",
        max_length=255
    )
    price = models.FloatField(
        verbose_name="价格",
    )
    Weekly_fluctuations = models.FloatField(
        verbose_name="周涨跌(%)",
    )

    def __str__(self):
        return self.zy_name

    class Meta:
        verbose_name = "中药价格信息"
        verbose_name_plural = verbose_name
