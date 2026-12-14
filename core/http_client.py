import requests

USER_AGENT = "Vulnera/0.1 (analisis de seguridad; +https://github.com/ajosmarvaz-cmyk/VULNERA_es)"
TIMEOUT = 10


def preparar_url(url):
    url = url.strip()
    if "://" not in url:
        url = "https://" + url
    return url


def visitar(url):
    resultado = {
        "url_pedida": url,
        "url_final": None,
        "codigo": None,
        "cabeceras": {},
        "cookies": [],
        "redirecciones": [],
        "html": "",
        "error": None,
    }

    url = preparar_url(url)
    if not (url.startswith("http://") or url.startswith("https://")):
        resultado["error"] = "Direccion no valida: solo se admiten http y https"
        return resultado

    try:
        respuesta = requests.get(
            url,
            headers={"User-Agent": USER_AGENT},
            timeout=TIMEOUT,
            allow_redirects=True,
        )
    except requests.exceptions.SSLError:
        resultado["error"] = "El certificado de seguridad de la web no es valido"
    except requests.exceptions.Timeout:
        resultado["error"] = "La web tardo demasiado en responder"
    except requests.exceptions.TooManyRedirects:
        resultado["error"] = "La web hizo demasiadas redirecciones"
    except requests.exceptions.ConnectionError:
        resultado["error"] = "No se pudo conectar con la web"
    except requests.exceptions.RequestException as fallo:
        resultado["error"] = "Error inesperado: " + str(fallo)
    else:
        resultado["url_final"] = respuesta.url
        resultado["codigo"] = respuesta.status_code
        resultado["html"] = respuesta.text

        for nombre, valor in respuesta.headers.items():
            resultado["cabeceras"][nombre.lower()] = valor

        for salto in respuesta.history:
            resultado["redirecciones"].append(str(salto.status_code) + " " + salto.url)

        for paso in respuesta.history + [respuesta]:
            for cookie in paso.raw.headers.getlist("Set-Cookie"):
                resultado["cookies"].append(cookie)

    return resultado