from starlette_admin import Link
from starlette_admin.contrib.sqla import Admin

from excerpts.admin.views import author_view, excerpt_view, source_view, tag_view
from excerpts.core.config import config
from excerpts.core.db import engine

secret_key = config.ADMIN_SECRET_KEY.get_secret_value() if config.ADMIN_SECRET_KEY else None

admin = Admin(session_provider=engine, title="Excerpts Admin", secret_key=secret_key)
admin.add_view(author_view.view)
admin.add_view(excerpt_view.view)
admin.add_view(source_view.view)
admin.add_view(tag_view.view)


admin.add_link(Link(menu_label="API Docs", icon="fa-solid fa-file-contract", url="/api/docs", target="_blank"))
