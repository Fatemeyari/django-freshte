from django.contrib.auth.mixins import UserPassesTestMixin
from accounts.models import UserType

class HasNormalUserAccessPermission(UserPassesTestMixin):
    def test_func(self):
        if self.request.user.is_authenticated:
            if self.request.user.type==UserType.normal.value:
                return True
        else:
            return False


class HasAdminAccessPermission(UserPassesTestMixin):
    def test_func(self):
        if self.request.user.is_authenticated:
            if self.request.user.type==UserType.admin.value:
                return True
        else:
            return False


class HasLeaderAccessPermission(UserPassesTestMixin):
    def test_func(self):
        if self.request.user.is_authenticated:
            if self.request.user.type==UserType.leader.value:
                return True
        else:
            return False
