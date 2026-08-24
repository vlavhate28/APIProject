from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr

app = FastAPI(title="Customer API")


class Customer(BaseModel):
    customer_id: int
    name: str
    email: EmailStr

class CustomerCreate(BaseModel):
    name: str
    email: EmailStr


customers = {
    101: Customer(
        customer_id=101,
        name="John",
        email="john@example.com"
    ),
    102: Customer(
        customer_id=102,
        name="Alice",
        email="alice@example.com"
    ),
    103: Customer(
        customer_id=103,
        name="Bob",
        email="bob@example.com"
    ),

    104: Customer(
        customer_id=104,
        name="Gundya",
        email="gundya@example.com"
    )

    
}


@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):

    if customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customers[customer_id]


@app.post("/customers/{customer_id}")
def post_customer(customer_id: int):

    if customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customers[customer_id]

@app.post("/customers", status_code=201)
def create_customer(customer: Customer):

    if customer.customer_id in customers:
        raise HTTPException(
            status_code=409,
            detail="Customer already exists"
        )

    customers[customer.customer_id] = customer

    return customer


@app.put("/customers/{customer_id}")
def update_customer(
    customer_id: int,
    customer: CustomerCreate
):

    if customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    updated_customer = Customer(
        customer_id=customer_id,
        name=customer.name,
        email=customer.email
    )

    customers[customer_id] = updated_customer

    return updated_customer

@app.delete("/customers/{customer_id}", status_code=204)
def delete_customer(customer_id: int):

    if customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    del customers[customer_id]

    return None