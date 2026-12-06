from pydantic import BaseModel, Field


class Product(BaseModel):
    id: int | None = None
    external_id: str = ""
    title: str
    description: str = ""
    price: float = 0.0
    cost: float = 0.0
    stock: int = 0
    status: str = "draft"


class Order(BaseModel):
    id: int | None = None
    external_id: str
    product_external_id: str = ""
    amount: float = 0.0
    cost: float = 0.0
    fee: float = 0.0
    status: str = "paid"
    created_at: str = ""
    delivered_at: str = ""


class InventoryItem(BaseModel):
    id: int | None = None
    product_external_id: str
    stock: int = 0
    card_count: int = 0
    card_hashes: list[str] = Field(default_factory=list)


class DeliveryRecord(BaseModel):
    id: int | None = None
    order_external_id: str
    status: str = "pending"
    updated_at: str = ""


class PriceSuggestion(BaseModel):
    product_external_id: str
    current_price: float
    suggested_price: float
    reason: str


class FinanceRecord(BaseModel):
    day: str
    revenue: float
    cost: float
    fees: float
    profit: float


class KBEntry(BaseModel):
    id: int | None = None
    question: str
    answer: str
    keywords: str = ""


class AuditEntry(BaseModel):
    id: int | None = None
    action: str
    detail: str = ""
    created_at: str = ""


class ApprovalRequest(BaseModel):
    id: int | None = None
    action: str
    detail: str = ""
    status: str = "pending"
