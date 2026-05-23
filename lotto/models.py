from django.db import models
from django.contrib.auth.models import User

# 1. 관리자가 추첨한 회차별 당첨 번호 테이블
class LottoDraw(models.Model):
    round_number = models.PositiveIntegerField(unique=True, verbose_name="회차")
    num1 = models.PositiveIntegerField()
    num2 = models.PositiveIntegerField()
    num3 = models.PositiveIntegerField()
    num4 = models.PositiveIntegerField()
    num5 = models.PositiveIntegerField()
    num6 = models.PositiveIntegerField()
    bonus_num = models.PositiveIntegerField(verbose_name="보너스 번호")
    draw_date = models.DateTimeField(auto_now_add=True, verbose_name="추첨일")

    class Meta:
        verbose_name = "로또 추첨 관리"
        verbose_name_plural = "로또 추첨 관리"

    def __str__(self):
        return f"제 {self.round_number}회 당첨번호"

# 2. 사용자가 구매한 로또 번호 테이블
class LottoPurchase(models.Model):
    SELECTION_CHOICES = [
        ('AUTO', '자동'),
        ('MANUAL', '수동'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="구매자")
    round_number = models.PositiveIntegerField(verbose_name="구매 회차")
    is_auto = models.CharField(max_length=6, choices=SELECTION_CHOICES, default='AUTO', verbose_name="자동/수동")
    
    num1 = models.PositiveIntegerField()
    num2 = models.PositiveIntegerField()
    num3 = models.PositiveIntegerField()
    num4 = models.PositiveIntegerField()
    num5 = models.PositiveIntegerField()
    num6 = models.PositiveIntegerField()
    
    purchase_date = models.DateTimeField(auto_now_add=True, verbose_name="구매일")
    rank = models.IntegerField(default=-1, verbose_name="당첨 등수") # -1: 미정산, 0: 낙첨, 1~5: 1~5등

    class Meta:
        verbose_name = "로또 구매 내역"
        verbose_name_plural = "로또 구매 내역"

    def __str__(self):
        return f"{self.user.username} - {self.round_number}회 ({self.get_is_auto_display()})"