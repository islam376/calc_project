# app/basket/routers.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession

# Импортируем get_db прямо из вашего файла database
from app.database import get_db
# Импортируем паспорт-зависимость для проверки куки
from app.users.auth import get_current_user

# Импортируем необходимые модели
from app.users.models import User
from app.products.models import Product
from app.basket.models import BasketItem

router = APIRouter(prefix="/basket", tags=["Корзина"])


# 1. ЭНДПОИНТ: ДОБАВИТЬ ТОВАР В КОРЗИНУ
@router.post("/add")
async def add_item_to_basket(
    product_id: int, 
    quantity: int = 1,
    current_user: User = Depends(get_current_user),  # Защищаем роутер токеном
    db: AsyncSession = Depends(get_db)               # Подключаем вашу сессию
):
    if quantity <= 0:
        raise HTTPException(status_code=400, detail="Количество должно быть больше 0")

    # Проверяем, существует ли вообще такой товар в магазине
    product_result = await db.execute(select(Product).where(Product.id == product_id))
    if not product_result.scalars().first():
        raise HTTPException(status_code=404, detail="Товар не найден")

    # Проверяем, есть ли уже этот товар в корзине у этого юзера
    basket_query = select(BasketItem).where(
        BasketItem.user_id == current_user.id,
        BasketItem.product_id == product_id
    )
    basket_result = await db.execute(basket_query)
    existing_item = basket_result.scalars().first()

    if existing_item:
        # Если товар уже в корзине — просто прибавляем количество
        existing_item.quantity += quantity
        await db.commit()
        return {"message": f"Количество товара обновлено. Теперь в корзине: {existing_item.quantity}"}

    # Если товара нет — создаем новую строчку в журнале корзины
    new_item = BasketItem(
        user_id=current_user.id,
        product_id=product_id,
        quantity=quantity
    )
    db.add(new_item)
    await db.commit()
    return {"message": "Товар успешно добавлен в корзину"}


# 2. ЭНДПОИНТ: ПОКАЗАТЬ ВСЮ КОРЗИНУ И ПОДСЧИТАТЬ СУММУ
@router.get("/me")
async def get_my_basket(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    # Делаем запрос в базу. 
    # joinedload(BasketItem.product) — магия SQLAlchemy, которая по вашему жёлтому слову "Product"
    # автоматически за один запрос достанет из базы все данные самого товара (цену, имя).
    query = select(BasketItem).where(BasketItem.user_id == current_user.id).options(joinedload(BasketItem.product))
    result = await db.execute(query)
    items = result.scalars().all()

    # Считаем итоговую стоимость всей корзины на лету
    total_price = 0
    basket_list = []
    
    for item in items:
        item_total = item.product.price * item.quantity  # Цена товара * количество
        total_price += item_total
        
        basket_list.append({
            "basket_item_id": item.id,
            "product_name": item.product.name,
            "price_per_item": item.product.price,
            "quantity": item.quantity,
            "item_total_price": item_total
        })

    return {
        "user_email": current_user.email,
        "items": basket_list,
        "total_basket_price": total_price  # Общая сумма к оплате за всё
    }
