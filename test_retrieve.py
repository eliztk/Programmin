from retrieve import retrieve


def test_sql_injection_search():
    results = retrieve("Як запобігти SQL-ін'єкціям?")

    documents = results["documents"][0]

    assert len(documents) > 0
    assert "SQL Injection Prevention" in results["metadatas"][0][0]["title"]