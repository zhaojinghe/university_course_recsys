"""
创建默认管理员账号，用于 Vue 管理端登录。
用法: python manage.py create_admin
默认: 用户名 admin，密码 123456（与需求中的测试密码一致）
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = "创建默认管理员账号 (admin / 123456)"

    def handle(self, *args, **options):
        username = "admin"
        password = "123456"
        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f"用户 {username} 已存在，跳过创建。可直接使用该账号登录管理端。"))
            return
        User.objects.create_superuser(username=username, email="admin@localhost", password=password)
        self.stdout.write(self.style.SUCCESS(f"已创建管理员: 用户名 {username}，密码 {password}"))
        self.stdout.write("请使用以上账号登录 Vue 管理端 (http://localhost:5173)。")
