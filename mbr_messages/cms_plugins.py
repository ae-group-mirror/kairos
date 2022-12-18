""" member messages plugin """
from cms.models import CMSPlugin                                # type: ignore
from cms.plugin_base import CMSPluginBase                       # type: ignore
from cms.plugin_pool import plugin_pool                         # type: ignore

from mbr_messages.views import extend_context, get_queryset


@plugin_pool.register_plugin
class MemberMessagesPlugin(CMSPluginBase):
    """ member messages plug-in """
    model = CMSPlugin
    render_template = "membermessage_plugin.html"
    cache = False

    def render(self, context, instance, placeholder):
        """ add context (simulating MemberMessageListView.get_context_data()/.get_queryset()) """
        context = super().render(context, instance, placeholder)
        context['object_list'] = get_queryset()
        extend_context(context, context['request'])
        return context
