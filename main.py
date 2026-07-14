from fastapi import FastAPI, Depends, HTTPException, Request, status
from database import get_db, Base
from sqlalchemy.orm import Session
from models import AssetsModel
from services import(
    get_all_assets_service,
    get_asset_by_id_service,
    search_asset_service,
    create_asset_service,
    update_asset_service,
    delete_asset_service
)
from schemas import EditAssset, APIResponse

app = FastAPI()

@app.get('/')
def start():
    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'API is running',
        'data': None
    }
    
@app.get('/it-assets')
def get_all_assets(db: Session = Depends(get_db)):
    data = get_all_assets_service(db)
    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Lấy danh sách thiết bị thành công',
        'data': data
    }
    
@app.post('/it-assets')
def create_asset(new_asset: EditAssset, db: Session = Depends(get_db)):
    data = create_asset_service(new_asset, db)
    return {
        'statusCode': status.HTTP_201_CREATED,
        'error': None,
        'message': 'Thêm thiết bị thành công',
        'data': data
    }  
    
@app.get('/it-assets/search')
def search_asset(keyword: str, db: Session = Depends(get_db)):
    data = search_asset_service(keyword, db)
    if data is None:
        raise HTTPException(status_code=404, detail='Asset Not Found')
    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Tìm kiếm thành công',
        'data': data
    }  
    
    
@app.get('/it-assets/{id}')
def get_asset_by_id(id: int, db: Session = Depends(get_db)):
    data = get_asset_by_id_service(id, db)
    if data is None:
        raise HTTPException(status_code=404, detail='Asset Not Found')
    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Lấy thiết bị thành công',
        'data': data
    }
    
@app.put('/it-assets/{id}')
def update_asset(id: int, update_asset: EditAssset, db: Session = Depends(get_db)):
    data = update_asset_service(id, update_asset, db)
    if data is None:
        raise HTTPException(status_code=404, detail='Asset Not Found')
    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Sửa thông tin thành công',
        'data': data
    }
    
@app.delete('/it-assets/{id}')
def delete_asset(id: int, db: Session = Depends(get_db)):
    data = delete_asset_service(id, db)
    if data is None:
        raise HTTPException(status_code=404, detail='Asset Not Found')
    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Xóa thiết bị thành công',
        'data': data
    }

