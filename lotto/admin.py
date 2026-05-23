import random
from django.contrib import admin
from .models import LottoDraw, LottoPurchase

@admin.register(LottoPurchase)
class LottoPurchaseAdmin(admin.ModelAdmin):
    # 관리자가 판매 내역을 한눈에 확인할 수 있는 컬럼 지정
    list_display = ('id', 'user', 'round_number', 'is_auto', 'display_numbers', 'rank', 'purchase_date')
    list_filter = ('round_number', 'is_auto', 'rank')
    
    def display_numbers(self, obj):
        return f"[{obj.num1}, {obj.num2}, {obj.num3}, {obj.num4}, {obj.num5}, {obj.num6}]"
    display_numbers.short_description = "선택 번호"

    # 사용자가 번호를 구매(데이터 추가)할 때 작동하는 로직
    def save_model(self, request, obj, form, change):
        # 만약 '자동'을 선택했다면 random.sample로 1~45 중 6개 번호를 뽑아 자동 정렬하여 저장
        if obj.is_auto == 'AUTO' and not change:
            numbers = sorted(random.sample(range(1, 46), 6))
            obj.num1 = numbers[0]
            obj.num2 = numbers[1]
            obj.num3 = numbers[2]
            obj.num4 = numbers[3]
            obj.num5 = numbers[4]
            obj.num6 = numbers[5]
        super().save_model(request, obj, form, change)


@admin.register(LottoDraw)
class LottoDrawAdmin(admin.ModelAdmin):
    list_display = ('round_number', 'display_winning_numbers', 'bonus_num', 'draw_date')
    
    def display_winning_numbers(self, obj):
        return f"[{obj.num1}, {obj.num2}, {obj.num3}, {obj.num4}, {obj.num5}, {obj.num6}]"
    display_winning_numbers.short_description = "당첨 번호"

    # 관리자가 추첨 번호를 생성하면, 자동으로 해당 회차 구매자들의 등수를 정산하는 대박 기능(Action)
    actions = ['calculate_ranks']

    @admin.action(description='선택한 회차의 당첨 등수 정산하기')
    def calculate_ranks(self, request, queryset):
        for draw in queryset:
            # 해당 회차의 당첨 번호를 셋(Set)으로 묶음
            winning_set = {draw.num1, draw.num2, draw.num3, draw.num4, draw.num5, draw.num6}
            
            # 해당 회차에 판매된 모든 로또 조회
            purchases = LottoPurchase.objects.filter(round_number=draw.round_number)
            
            for p in purchases:
                user_set = {p.num1, p.num2, p.num3, p.num4, p.num5, p.num6}
                # 몇 개나 맞췄는지 교집합 개수 계산
                match_count = len(winning_set.intersection(user_set))
                
                # 로또 등수 판별 규칙 라이팅
                if match_count == 6:
                    p.rank = 1
                elif match_count == 5 and (draw.bonus_num in user_set):
                    p.rank = 2
                elif match_count == 5:
                    p.rank = 3
                elif match_count == 4:
                    p.rank = 4
                elif match_count == 3:
                    p.rank = 5
                else:
                    p.rank = 0 # 낙첨
                p.save()
        self.message_user(request, "선택한 회차의 당첨 정산이 성공적으로 완료되었습니다!")