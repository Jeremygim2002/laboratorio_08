from agente_ucv.agent import explicar_concepto


def test_explicar_concepto_existente():
	resultado = explicar_concepto("API")
	assert resultado["status"] == "success"
	assert "API" in resultado["explicacion"]


def test_explicar_concepto_no_existente():
	resultado = explicar_concepto("compilador")
	assert resultado["status"] == "not_found"
	assert resultado["explicacion"] == "Concepto no registrado."
