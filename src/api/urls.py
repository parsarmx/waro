from django.urls import include, path
from src.api.url_patterns_v0.openapi import openapi_urlpatterns
from src.api.url_patterns_v0.authentication import authentication_urlpatterns
from settings import ENABLE_SWAGGER

V_0_url_patterns = [
    path("auth/", include(authentication_urlpatterns)),
]

if ENABLE_SWAGGER:
    V_0_url_patterns += [
        path("openapi/", include(openapi_urlpatterns)),
    ]


urlpatterns = [
    path("v0/", include(V_0_url_patterns)),
]
