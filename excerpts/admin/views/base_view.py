from starlette_admin.contrib.sqla import ModelView


class BaseView(ModelView):
    """
    Base class for all views.
    All behavior that should apply to all views belongs here.
    """

    exclude_fields_from_create = ["created_at"]
    exclude_fields_from_edit = ["created_at"]
    exclude_fields_from_import = ["created_at"]
    exporters = ["csv", "json", "pdf"]
    page_size = 20
    page_size_options = [20, 50, 100, -1]
