from starlette_admin.fields import HasOne

from excerpts.admin.views.base_view import BaseView
from excerpts.models.source import Source


class SourceView(BaseView):
    key = "sources"
    icon = "fa-solid fa-book"

    fields = ["id", "title", HasOne("author", key="authors"), "type", "cover_image_file", "created_at"]
    searchable_fields = ["title", "type"]


view = SourceView(Source)
