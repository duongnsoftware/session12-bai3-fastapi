from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas import ShipmentUpdate
from shipments_service import update_shipment_service
app = FastAPI()
@app.put("/shipments/{shipment_id}", status_code=status.HTTP_200_OK)
def update_shipment(
    shipment_id: int, 
    shipment_update: ShipmentUpdate, 
    db: Session = Depends(get_db)
):
    updated_shipment = update_shipment_service(db, shipment_id, shipment_update)
    return {
        "message": "success",
        "data": {
            "id": updated_shipment.id,
            "tracking_code": updated_shipment.tracking_code,
            "receiver_name": updated_shipment.receiver_name,
            "delivery_address": updated_shipment.delivery_address
        }
    }