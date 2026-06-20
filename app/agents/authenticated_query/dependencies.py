from dataclasses import dataclass

@dataclass
class PrivateAgentDeps:

    role: str
    customer_id: int | None = None
    admin_id: int | None = None
    account_no: str | None = None