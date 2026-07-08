from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models import ShipmentModel
from schemas import ShipmentUpdate
def update_shipment_service(db: Session, shipment_id: int, shipment_update: ShipmentUpdate):
    shipment = db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()
    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment not found"
        )
    update_data = shipment_update.model_dump()
    for key, value in update_data.items():
        setattr(shipment, key, value)
    db.commit()
    db.refresh(shipment)
    return shipment