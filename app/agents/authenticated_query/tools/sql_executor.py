from app.database.mysql import SessionLocal
from sqlalchemy import text

def sql_executor_tool(sql_query: str):
    #DEBUG
    print("Generated SQL =", sql_query)

    db = SessionLocal()
    try:
        result = db.execute(text(sql_query))
        rows = [dict(row) for row in result.mappings().all()]

        print(type(rows))
        print(rows)

        return {"success": True,"data": rows}

    except Exception as ex:

        return {"success": False,"error": str(ex)}

    finally:
        db.close()