from django.contrib import admin
from .models import User, zy, zy_price


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email',)
    search_fields = ('email',)
    verbose_name = '邮箱'
    verbose_name_plural = '邮箱'


@admin.register(zy)
class ZyAdmin(admin.ModelAdmin):
    list_display = ('zy_name', 'by_name', 'Production_Time', 'Areas')
    search_fields = ('zy_name', 'by_name', 'Areas')
    verbose_name = '中药基本信息'
    verbose_name_plural = '中药基本信息'

    actions = ['remove_duplicates']

    def remove_duplicates(self, request, queryset):
        # 获取所有中药名称
        all_zy_names = list(zy.objects.values_list('zy_name', flat=True))
        unique_zy_names = set(all_zy_names)
        duplicates = [name for name in all_zy_names if all_zy_names.count(name) > 1]

        for name in duplicates:
            # 获取重复的中药对象
            duplicate_objects = zy.objects.filter(zy_name=name)
            main_object = duplicate_objects.first()
            duplicate_objects.exclude(id=main_object.id).delete()

        self.message_user(request, f"已删除 {len(duplicates)} 个重复的中药条目")

    remove_duplicates.short_description = "删除重复的中药条目"


@admin.register(zy_price)
class ZyPriceAdmin(admin.ModelAdmin):
    list_display = ('zy_name', 'Market', 'price', 'Weekly_fluctuations')
    search_fields = ('zy_name', 'Market')
    verbose_name = '中药价格信息'
    verbose_name_plural = '中药价格信息'

    actions = ['remove_duplicates']

    def remove_duplicates(self, request, queryset):
        # 获取所有组合的唯一值
        unique_combinations = set()
        duplicates = []

        for obj in zy_price.objects.all():
            combination = (obj.zy_name, obj.Market, obj.price)
            if combination in unique_combinations:
                duplicates.append(obj)
            else:
                unique_combinations.add(combination)

        # 删除重复的中药价格条目
        for obj in duplicates:
            obj.delete()

        self.message_user(request, f"已删除 {len(duplicates)} 个重复的中药价格条目")
    remove_duplicates.short_description = "删除重复的中药价格条目"
