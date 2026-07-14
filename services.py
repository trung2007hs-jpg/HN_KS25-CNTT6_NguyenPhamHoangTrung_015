from sqlalchemy.orm import Session
from models import AssetsModel
from schemas import EditAssset, APIResponse

def get_all_assets_service(db: Session):
    list_assets = db.query(AssetsModel).all()
    return list_assets

def get_asset_by_id_service(id: int, db: Session):
    asset = db.query(AssetsModel).filter(AssetsModel.id == id).first()
    if asset is None:
        return
    return asset

def search_asset_service(keyword: str, db: Session):
    list_assets = db.query(AssetsModel).filter(AssetsModel.asset_type.ilike(f'%{keyword}%')).all()
    if list_assets is None:
        return
    return list_assets   

def create_asset_service(new_asset: EditAssset, db: Session):
    asset = AssetsModel(**new_asset.model_dump())
    db.add(asset)
    db.commit()
    db.refresh(asset)
    return asset
    
def update_asset_service(id: int, update_asset: EditAssset, db: Session):
    asset = db.query(AssetsModel).filter(AssetsModel.id == id).first()
    if asset is None:
        return
    for key, value in update_asset.model_dump().items():
        setattr(asset, key, value)
    db.commit()
    db.refresh(asset)
    return asset

def delete_asset_service(id: int, db: Session):
    asset = db.query(AssetsModel).filter(AssetsModel.id == id).first()
    if asset is None:
        return
    db.delete(asset)
    db.commit()
    return asset
    
    
    