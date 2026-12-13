from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="UGX Mobile Wallet API")

@app.get("/")
def home():
    return {"message": "UGX Mobile Wallet API is running", "docs": "/docs", "balance": "/balance"}

wallet = {
    "balance": 0,
    "transactions": []
}


class AmountRequest(BaseModel):
    amount: int = Field(..., gt=0, description="Amount in whole UGX")


@app.get("/balance")
def get_balance():
    return {"balance": wallet["balance"], "currency": "UGX"}


@app.post("/deposit")
def deposit(payload: AmountRequest):
    wallet["balance"] += payload.amount
    tx = {
        "type": "DEPOSIT",
        "amount": payload.amount,
        "balance_after": wallet["balance"],
    }
    wallet["transactions"].append(tx)
    return tx


@app.post("/withdraw")
def withdraw(payload: AmountRequest):
    if payload.amount > wallet["balance"]:
        raise HTTPException(
            status_code=400,
            detail=f"Insufficient funds. Available: UGX {wallet['balance']:,}",
        )
    wallet["balance"] -= payload.amount
    tx = {
        "type": "WITHDRAW",
        "amount": payload.amount,
        "balance_after": wallet["balance"],
    }
    wallet["transactions"].append(tx)
    return tx


@app.get("/transactions")
def get_transactions():
    return {"count": len(wallet["transactions"]), "transactions": wallet["transactions"]}