from django.urls import include, path

# Try to use nested routers
# from rest_framework import routers
# from rest_framework_nested import routers
from rest_framework_extensions.routers import ExtendedSimpleRouter, ExtendedDefaultRouter

from rest_framework.documentation import include_docs_urls

from tools4msp import api_views
from tools4msp import api_v2_views

router = ExtendedDefaultRouter()
cs_router = router.register(r'domainareas',
                            api_views.DomainAreaViewSet,
                            )

cs_router = router.register(r'contexts',
                            api_v2_views.ContextViewSet,
                            )

cs_router = router.register(r'codedlabels',
                            api_v2_views.CodedLabelViewSet,
                            )

cs_router = router.register(r'casestudies',
                            api_v2_views.CaseStudyViewSet,
                            basename='casestudy')

cs_router.register(r'layers',
                   api_views.CaseStudyLayerViewSet,
                   basename='casestudylayer',
                   parents_query_lookups=['casestudy__id'])

cs_router.register(r'inputs',
                   api_views.CaseStudyInputViewSet,
                   basename='casestudyinput',
                   parents_query_lookups=['casestudy__id'])

cs_router = router.register(r'casestudyruns',
                            api_v2_views.CaseStudyRunViewSet,
                            basename='casestudyrun'
                            )

cs_router = router.register(r'pressureweights',
                            api_v2_views.WeightViewSet,
                            )

cs_router = router.register(r'sensitivities',
                            api_v2_views.SensitivityViewSet,
                            )

# from rest_framework_swagger.views import get_swagger_view
# schema_view = get_swagger_view(title='Tools4MSP API')

# Wire up our API using automatic URL routing.
# Additionally, we include login URLs for the browsable API.
urlpatterns = [
    path('', include(router.urls)),
    path('auth/createuser/', api_v2_views.CreateUserAPIView.as_view()),
]
