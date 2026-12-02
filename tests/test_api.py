import pytest

from utils.api_client import ClienteAPI

CAMPOS_POST = {"userId", "id", "title", "body"}


@pytest.fixture
def cliente_api():
    """Cliente de API nuevo para cada test (tests independientes)."""
    return ClienteAPI()


def test_api_01_obtener_lista_de_posts(cliente_api):
    respuesta = cliente_api.get("/posts")
    posts = respuesta.json()

    assert respuesta.status_code == 200, f"ERROR: Status esperado 200, obtenido {respuesta.status_code}"
    assert isinstance(posts, list), "ERROR: La respuesta debería ser una lista"
    assert len(posts) == 100, f"ERROR: Se esperaban 100 posts, obtuvo {len(posts)}"
    assert CAMPOS_POST <= posts[0].keys(), "ERROR: Faltan campos en el primer post"


def test_api_02_obtener_post_por_id(cliente_api):
    respuesta = cliente_api.get("/posts/1")
    post = respuesta.json()

    assert respuesta.status_code == 200, f"ERROR: Status esperado 200, obtenido {respuesta.status_code}"
    assert CAMPOS_POST <= post.keys(), "ERROR: Faltan campos en la respuesta"
    assert post["id"] == 1, f"ERROR: Se esperaba id 1, obtuvo {post['id']}"
    assert isinstance(post["title"], str) and post["title"] != "", "ERROR: El título está vacío o no es texto"


def test_api_03_crear_post(cliente_api):
    datos = {"title": "Post de prueba", "body": "Contenido de prueba", "userId": 1}

    respuesta = cliente_api.post("/posts", datos)
    creado = respuesta.json()

    assert respuesta.status_code == 201, f"ERROR: Status esperado 201, obtenido {respuesta.status_code}"
    assert creado["title"] == datos["title"], "ERROR: El título devuelto no coincide"
    assert creado["body"] == datos["body"], "ERROR: El contenido devuelto no coincide"
    assert creado["userId"] == datos["userId"], "ERROR: El userId devuelto no coincide"
    assert "id" in creado, "ERROR: La API no devolvió el id del recurso creado"


def test_api_04_eliminar_post(cliente_api):
    respuesta = cliente_api.delete("/posts/1")

    assert respuesta.status_code == 200, f"ERROR: Status esperado 200, obtenido {respuesta.status_code}"
    assert respuesta.json() == {}, "ERROR: Se esperaba un cuerpo vacío al eliminar"


def test_api_05_post_inexistente_devuelve_404(cliente_api):
    """Escenario negativo: recurso que no existe."""
    respuesta = cliente_api.get("/posts/99999")

    assert respuesta.status_code == 404, f"ERROR: Status esperado 404, obtenido {respuesta.status_code}"
    assert respuesta.json() == {}, "ERROR: Se esperaba un cuerpo vacío en el error 404"


def test_api_06_encadenado_post_y_su_usuario(cliente_api):
    """Encadenamiento: el userId obtenido en la 1ra peticion se usa en la 2da."""
    respuesta_post = cliente_api.get("/posts/1")
    id_usuario = respuesta_post.json()["userId"]

    respuesta_usuario = cliente_api.get(f"/users/{id_usuario}")
    usuario = respuesta_usuario.json()

    assert respuesta_post.status_code == 200, "ERROR: Falló la obtención del post"
    assert respuesta_usuario.status_code == 200, f"ERROR: Falló la obtención del usuario {id_usuario}"
    assert usuario["id"] == id_usuario, \
        f"ERROR: Se esperaba el usuario {id_usuario}, obtuvo {usuario['id']}"
    assert "@" in usuario["email"], "ERROR: El email del usuario no tiene formato válido"