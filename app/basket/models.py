from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from app.users.models import User
from app.products.models import Product


class BasketItem(Base):
    __tablename__ = "basket_items" # Имя таблицы товаров в базе

    id: Mapped[int] = mapped_column(primary_key=True, index=True) #Id
    
    # 1. Привязываем строку корзины к конкретному пользователю
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), 
        nullable=False
    )
    
    # 2. Привязываем строку корзины к конкретному продукту
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id", ondelete="CASCADE"), 
        nullable=False
    )
    
    # 3. Количество этого товара в корзине
    quantity: Mapped[int] = mapped_column(Integer, default=1, nullable=False)

    # Настраиваем связи SQLAlchemy ORM, чтобы легко вытягивать данные объектов
    user: Mapped["User"] = relationship(back_populates="basket_items")
    product: Mapped["Product"] = relationship()
