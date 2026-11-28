# ¿Encajo en tu vacante?
 
API en Python que compara la descripción de una vacante con mis habilidades y muestra dónde he usado cada una.
 
- **Demo:** https://TU-PORTAFOLIO.vercel.app
- **Documentación de la API:** https://TU-API.onrender.com/docs
> La API está en un plan gratuito: si lleva un rato sin uso, la primera petición puede tardar cerca de un minuto.
 
## Cómo funciona
 
1. Pegas el texto de una vacante en el portafolio.
2. El frontend en React lo envía a la API.
3. La API busca en el texto las tecnologías de mi lista.
4. Devuelve cada coincidencia con su evidencia.
La búsqueda es por palabra exacta y no usa inteligencia artificial.
 
## Tecnologías
 
- Python y FastAPI
- Uvicorn
- React (en el portafolio)
- Render (API) y Vercel (frontend)
## Ejecutar en local
 
Necesitas Python 3 instalado.
 
```bash
git clone https://github.com/Nicolasld222/match-vacante-api.git
cd match-vacante-api
python -m venv .venv
```
 
Activa el entorno virtual:
 
```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
 
# Linux o macOS
source .venv/bin/activate
```
 
Instala las dependencias y arranca el servidor:
 
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
 
Abre http://localhost:8000/docs para probar la API.
 
## Uso
 
`POST /match`
 
Petición (máximo 5000 caracteres):
 
```json
{
  "texto": "Buscamos desarrollador con PHP, Laravel y AWS"
}
```
 
Respuesta:
 
```json
[
  { "skill": "php", "evidencia": "Proyecto donde lo usaste" },
  { "skill": "laravel", "evidencia": "Proyecto donde lo usaste" }
]
```
 
## Despliegue en Render
 
| Campo | Valor |
|---|---|
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
 
El dominio del frontend debe estar en `allow_origins`, dentro de `main.py`.
 
## Mejoras pendientes
 
- [ ] Reconocer sinónimos (por ejemplo, "JS" y "JavaScript")
- [ ] Agregar pruebas con pytest
- [ ] Guardar las tecnologías más solicitadas en PostgreSQL
## Autor
 
**Nicolás Londoño** · [GitHub](https://github.com/Nicolasld222)
 