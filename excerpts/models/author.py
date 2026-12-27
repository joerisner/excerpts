from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from excerpts.models.base import Base, IdCreatedAtMixin


class Author(IdCreatedAtMixin, Base):
    __tablename__ = "authors"

    first_name: Mapped[str | None] = mapped_column(String(50))  # Nullable allows for mononyms.
    last_name: Mapped[str] = mapped_column(String(50))

    sources = relationship("Source", back_populates="author", cascade="all, delete-orphan", order_by="Source.id")

    def __str__(self) -> str:
        """Object representation for admin panel relationship columns."""
        return f"{self.first_name} {self.last_name}" if self.first_name else self.last_name
