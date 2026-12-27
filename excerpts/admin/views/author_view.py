from excerpts.admin.views.base_view import BaseView
from excerpts.models.author import Author


class AuthorView(BaseView):
    key = "authors"
    icon = "fa fa-user"

    fields = ["id", "first_name", "last_name", "created_at"]
    searchable_fields = ["first_name", "last_name"]

    form_layout = [("first_name", "last_name")]


view = AuthorView(Author)
