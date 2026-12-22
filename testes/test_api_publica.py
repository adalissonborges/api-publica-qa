"""Testes contra APIs públicas reais: ViaCEP e JSONPlaceholder.

Diferente dos outros repos do portfólio, aqui o sistema testado não é meu:
as respostas vêm de serviços de terceiros, com comportamento que precisa ser
investigado e documentado — não assumido.
"""
import requests

VIACEP = "https://viacep.com.br/ws"
JSONPLACEHOLDER = "https://jsonplaceholder.typicode.com"
TIMEOUT = 15


# --- ViaCEP ---------------------------------------------------------------

def test_ct01_cep_valido_retorna_endereco():
    r = requests.get(f"{VIACEP}/01001000/json/", timeout=TIMEOUT)
    assert r.status_code == 200
    dados = r.json()
    assert dados["cep"] == "01001-000"
    assert dados["logradouro"] == "Praça da Sé"
    assert dados["bairro"] == "Sé"
    assert dados["localidade"] == "São Paulo"
    assert dados["uf"] == "SP"


def test_ct02_cep_inexistente_retorna_erro_no_corpo():
    # Achado: CEP bem-formado mas inexistente NÃO retorna 404.
    # A API responde 200 com {"erro": "true"} no corpo.
    # Quem consome precisa tratar o corpo, não só o status.
    r = requests.get(f"{VIACEP}/99999999/json/", timeout=TIMEOUT)
    assert r.status_code == 200
    assert r.json() == {"erro": "true"}


def test_ct03_cep_malformado_retorna_400():
    for cep in ("abc", "123", "01001-00"):
        r = requests.get(f"{VIACEP}/{cep}/json/", timeout=TIMEOUT)
        assert r.status_code == 400, cep


def test_ct04_contrato_tipos_dos_campos():
    r = requests.get(f"{VIACEP}/01001000/json/", timeout=TIMEOUT)
    dados = r.json()
    for campo in ("cep", "logradouro", "bairro", "localidade", "uf", "ibge", "ddd"):
        assert campo in dados, campo
        assert isinstance(dados[campo], str), campo
    assert len(dados["uf"]) == 2


# --- JSONPlaceholder --------------------------------------------------------

def test_ct05_get_lista_e_por_id():
    r = requests.get(f"{JSONPLACEHOLDER}/posts", timeout=TIMEOUT)
    assert r.status_code == 200
    posts = r.json()
    assert isinstance(posts, list) and len(posts) == 100

    r = requests.get(f"{JSONPLACEHOLDER}/posts/1", timeout=TIMEOUT)
    assert r.status_code == 200
    post = r.json()
    assert post["id"] == 1
    assert isinstance(post["userId"], int)
    assert isinstance(post["title"], str) and post["title"]
    assert isinstance(post["body"], str) and post["body"]


def test_ct06_get_id_inexistente_retorna_404():
    r = requests.get(f"{JSONPLACEHOLDER}/posts/9999", timeout=TIMEOUT)
    assert r.status_code == 404


def test_ct07_post_cria_mas_nao_persiste():
    # Achado documentado: a API simula a criação (201 + id novo),
    # mas não persiste — o GET do id criado retorna 404.
    payload = {"title": "qa", "body": "teste de API pública", "userId": 1}
    r = requests.post(f"{JSONPLACEHOLDER}/posts", json=payload, timeout=TIMEOUT)
    assert r.status_code == 201
    criado = r.json()
    assert criado["title"] == payload["title"]
    assert criado["id"] == 101

    r = requests.get(f"{JSONPLACEHOLDER}/posts/{criado['id']}", timeout=TIMEOUT)
    assert r.status_code == 404  # não persistiu


def test_ct08_put_patch_delete():
    r = requests.put(
        f"{JSONPLACEHOLDER}/posts/1",
        json={"id": 1, "title": "atualizado", "body": "corpo", "userId": 1},
        timeout=TIMEOUT,
    )
    assert r.status_code == 200
    assert r.json()["title"] == "atualizado"

    r = requests.patch(
        f"{JSONPLACEHOLDER}/posts/1", json={"title": "parcial"}, timeout=TIMEOUT
    )
    assert r.status_code == 200
    assert r.json()["title"] == "parcial"

    r = requests.delete(f"{JSONPLACEHOLDER}/posts/1", timeout=TIMEOUT)
    assert r.status_code == 200
