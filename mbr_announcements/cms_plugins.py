""" member announcements plugin """
from cms.models import CMSPlugin                                    # type: ignore
from cms.plugin_base import CMSPluginBase                           # type: ignore
from cms.plugin_pool import plugin_pool                             # type: ignore

from mbr_announcements.views import extend_context, get_queryset


@plugin_pool.register_plugin
class MemberAnnouncementsPlugin(CMSPluginBase):         # pylint: disable=duplicate-code # MemberMessagesPlugin
    """ member announcements plug-in """
    # pylint: disable=duplicate-code # duplicate: MemberMessagesPlugin
    model = CMSPlugin
    render_template = "memberannouncement_plugin.html"
    cache = False

    def render(self, context, instance, placeholder):
        """ add context (simulating AnnouncementsListView.get_context_data()/.get_queryset()) """
        context = super().render(context, instance, placeholder)
        request = context['request']
        context['object_list'] = get_queryset(request)
        extend_context(context, request)
        return context
