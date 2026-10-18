from django.contrib.auth.forms import PasswordChangeForm
from django.utils.translation import gettext_lazy as _

class NormalUserSecurityEditForm(PasswordChangeForm):
    error_messages = {
        "password_incorrect": _(
            "پسورد قدیمی شما نادرست است. لطفا دوباره تلاش کنید."

        ),
        "password_mismatch": _(
            "دو پسورد ورودی با هم مطابقت ندارند."

        )
    }

