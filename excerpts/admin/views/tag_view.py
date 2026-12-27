from excerpts.admin.views.base_view import BaseView
from excerpts.models.tag import Tag


class TagView(BaseView):
    key = "tags"
    icon = "fa-solid fa-tag"

    fields = ["id", "name", "slug", "created_at"]
    searchable_fields = ["name"]


view = TagView(Tag)
