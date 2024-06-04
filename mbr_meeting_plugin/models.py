""" member meetings model """
from typing import cast

from django.conf import settings                                # type: ignore
from django.contrib.auth.models import User                     # type: ignore
from django.db import models                                    # type: ignore

from kairos.utils import member_full_name


class MemberMeeting(models.Model):
    """ member meetings model """
    mt_author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    mt_language = models.CharField(max_length=3, choices=settings.LANGUAGES)
    mt_text = models.TextField()
    mt_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # passing self.mt_author to member_full_name() results in
        # .. AttributeError: 'ForwardManyToOneDescriptor' object has no attribute 'username'
        return (f"{self.__class__.__name__}-{self.mt_created}={self.mt_language}"
                f"@{member_full_name(cast(User, self.mt_author))}"
                f":{self.mt_text}")
