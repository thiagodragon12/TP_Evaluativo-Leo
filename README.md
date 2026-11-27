# Instalacion y ejecutado de la API:
### El primer paso es simplemente ir hasta el repositorio de GitHub y utilizar este comando para poder copiar cada archivo que esta en ella
```
    git clone https://github.com/thiagodragon12/TP-Evaluativo-Leo.git
```
### Luego de ello procederemos a crear el entorno virtual y activarlo
```
    python -m venv env
    env/Scripts/activate
```
### Instalas los requirements mediante el archivo .txt
```
    pip install -f requirements.txt
```
```
    fastapi dev main.py
```


# Documento de diseño:
## politicas de borrado:

|tablas | referencias | restricciones| justificados|
|--------|------------|--------------|-------------|
|prestamos.persona| socio.id|RESTRICT| Se conserva el historial de prestamos. Para dar de baja a un socio se lo marca inactivo en lugar de borrarlo|
|prestamos.lista|consoleList.id|RESTRICT|un ejemplar que tiene prestamos no puede eliminarse|
|consoleList.juego|juegos.id|CASCADE|si se borra un juego, sus ejemplares no tienen sentido solos. si alguno tiene prestamos, bloquea todo el borrado|

# interfaces y conexion entre capas:
### arquitectura por capas:
#### Routers: definen los endpoints y reciben/validan la request. No contien la logica de negocio.
#### Interfaces: esta permite describir por eejemplo: que contrato define cada una, que metodos debera llevar cada manayer, etc.
#### Managers: contienen la logica y las validaciones de la API.
#### Models: estructuran la base de datos mediante pydantic haciendo que nada que no sea del tipo requerido pase por ella.

### como se suelen conectar:
#### el router recibe la request, obtiene la conexion y el manager mediante Depends ejecuta las consultas SQL devolviendo el resultado o lanzando un HTTPExcetion si esta hechoo para que pase algo en concreto.

# Endpoints y Filtros:


|metodo| ruta| descripcion|filtros|
|------|-----|------------|--------|
|GET|/juego| ver juegos creados|titulo, genero, consola, clasificacion|
|GET|/consoleList| ver listas creadas|la conexion entre ambas DB|
|GET|/socio| ver socios creados|nombre, apellido, actividad|
|GET|/prestamo| ver prestamos creados|la conexion de las DB|
|POST|/juego|crear los juegos||
|POST|/consoleList|crear las listas en conjunto con datos de la tabla juego||
|POST|/socio| crear socios||
|POST|/prestamo| crear prestamos en conjuntos de las tablas socio y consoleList||
|PUT|/juego| modificar juego|id|
|PUT|/consoleList|modificar lista|id|
|PUT|/socio| modificar socio|id|
|PUT|/prestamo| modificar prestamo|id|
|DELETE|/all|borrar juegos, listas, socios, prestamos|id|


# Decisiones ante ambigüedades del enunciado
### cada error tiene su propio codigo HTTP:
#### en este trabajo utiliza el 404, 403, 409 y 500 para los HTTPException.
### que listas se pueden y cuales no:
#### añadi que cuando se cree un prestamo la disponibilidad en lista pase de True a False para que no se pueda volver a utilizar, lo mismo hice con los socios que no estaban muy activos.
### cuando se crea se revisa todo:
#### yo con esto me refiero a que antes de que se cree el juego, se rebisa si todos los datos fueron modificados y no sean None o el valor predeterminado que brinda fastapi.