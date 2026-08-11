""" member messages plugin """
from cms.models import CMSPlugin                                    # type: ignore
from cms.plugin_base import CMSPluginBase                           # type: ignore
from cms.plugin_pool import plugin_pool                             # type: ignore

from mbr_messages.views import extend_context, get_queryset


@plugin_pool.register_plugin
class MemberMessagesPlugin(CMSPluginBase):  # pylint: disable=duplicate-code # similar to MemberAnnouncementsPlugin
    """ member messages plug-in """
    # pylint: disable=duplicate-code # duplicate: MemberAnnouncementsPlugin
    model = CMSPlugin
    render_template = "membermessage_plugin.html"
    cache = False

    def render(self, context, instance, placeholder):
        """ add context (simulating MemberMessageListView.get_context_data()/.get_queryset()) """
        context = super().render(context, instance, placeholder)
        request = context['request']
        context['object_list'] = get_queryset(request)
        extend_context(context, request)
        return context
