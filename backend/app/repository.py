"""Catálogo genérico; preserva contratos e IDs existentes."""
from sqlalchemy import select
from .models import Content
from .database import session
FIELDS=('id','name','category','district','description','address','status')
def serialize(item): return {k:getattr(item,k) for k in FIELDS}
def list_contents(include_pending=False):
    with session() as db:
        query=select(Content).order_by(Content.id)
        if not include_pending: query=query.where(Content.status=='published')
        return [serialize(x) for x in db.scalars(query)]
def get_content(content_id):
    with session() as db:
        item=db.get(Content,content_id)
        return serialize(item) if item else None
def save_content(data,content_id=None):
    with session() as db:
        item=db.get(Content,content_id) if content_id is not None else Content()
        for k,v in data.items(): setattr(item,k,v)
        db.add(item);db.commit();return serialize(item)
def delete_content(content_id):
    with session() as db:
        item=db.get(Content,content_id)
        if item: db.delete(item);db.commit()
