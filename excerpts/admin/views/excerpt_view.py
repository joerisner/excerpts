from starlette_admin.fields import HasMany, HasOne

from excerpts.admin.views.base_view import BaseView
from excerpts.models.excerpt import Excerpt


class ExcerptView(BaseView):
    key = "excerpts"
    icon = "fa-solid fa-quote-left"

    fields = [
        "id",
        "content",
        "locator",
        HasOne("source", key="sources"),
        HasMany("tags", key="tags"),
        "meta",
        "created_at",
    ]
    searchable_fields = ["content", "meta"]

    form_layout = ["content", ("locator", "source"), "tags", "meta"]


view = ExcerptView(Excerpt)
