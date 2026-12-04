"""Carga inicial do catálogo, sem apagar conteúdos existentes."""

import json

from sqlalchemy import select, func, text
from backend.app.database import session, ROOT
from backend.app.models import Content
from backend.app.schemas import ContentInput


with session() as db:

    if db.scalar(select(func.count()).select_from(Content)):
        raise SystemExit('Catálogo não vazio; carga cancelada.')

    seed_path = ROOT / 'backend/seed.json'

    records = json.loads(
        seed_path.read_text(encoding='utf-8')
    )

    for row in records:
        data = ContentInput.model_validate(row)

        db.add(
            Content(
                id=row['id'],
                **data.model_dump()
            )
        )

    db.flush()

    if db.bind.dialect.name == 'postgresql':
        db.execute(
            text(
                "SELECT setval("
                "pg_get_serial_sequence('contents','id'), "
                "(SELECT MAX(id) FROM contents))"
            )
        )

    db.commit()

    print(f'Catálogo carregado: {len(records)} registros.')