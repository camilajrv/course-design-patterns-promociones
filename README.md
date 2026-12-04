# Course Design Patterns - Refactored REST API

API REST académica desarrollada con Python, Flask y Flask-RESTful. La aplicación administra autenticación, productos, categorías y favoritos mediante un archivo JSON.

## Requisitos

- Python 3.10 o superior.
- pip.

## Instalación en Windows (PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

## Instalación en macOS / Linux

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

La API se inicia normalmente en `http://127.0.0.1:5000`.

## Autenticación

Enviar una solicitud `POST` a `/auth` con el siguiente JSON:

```json
{
  "username": "student",
  "password": "desingp"
}
```

La respuesta contiene el token académico. Para los endpoints protegidos, enviarlo en el encabezado `Authorization`.

> El token fijo es únicamente una simplificación del ejercicio académico. No debe utilizarse como mecanismo de autenticación en producción.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/auth` | Obtener token |
| GET | `/products` | Consultar productos |
| GET | `/products/<product_id>` | Consultar producto por ID |
| GET | `/products?category=<name>` | Filtrar productos por categoría |
| POST | `/products` | Crear producto |
| GET | `/categories` | Consultar categorías |
| GET | `/categories/<category_id>` | Consultar categoría por ID |
| POST | `/categories` | Crear categoría |
| DELETE | `/categories` | Eliminar categoría por nombre |
| GET | `/favorites` | Consultar favoritos |
| POST | `/favorites` | Agregar favorito |
| DELETE | `/favorites` | Eliminar favorito |
| POST | `/promotions/products/<product_id>/calculate` | Calcular descuento de un producto |

Los endpoints protegidos requieren el encabezado `Authorization`.

## Organización del proyecto

```text
course_design_patterns/
├── app.py
├── dependencies.py
├── db.json
├── endpoints/
│   ├── auth.py
│   ├── categories.py
│   ├── favorites.py
│   ├── products.py
│   ├── promotions.py
│   ├── decorators/
│   │   └── auth_required.py
│   └── services/
│       ├── auth_service.py
│       ├── category_service.py
│       ├── favorite_service.py
│       ├── product_service.py
│       └── promotion_service.py
├── discounts/
│   ├── discount_strategy.py
│   ├── percentage_discount.py
│   ├── fixed_amount_discount.py
│   ├── no_discount.py
│   └── discount_calculator.py
├── repositories/
│   ├── category_repository.py
│   ├── favorite_repository.py
│   └── product_repository.py
├── tests/
│   ├── test_promotions.py
│   └── test_services.py
└── utils/
    └── database_connection.py
```

## Pruebas automatizadas

Desde la raíz del proyecto, ejecutar:

```bash
python -m unittest discover -s tests -v
```

Las pruebas cubren las estrategias de descuento, las reglas de validación, el cálculo del precio final, la conservación del precio original y el endpoint protegido por autenticación.

## Decisiones de diseño de la refactorización

- **Decorator:** `require_auth` encapsula la validación del encabezado de autenticación y protege los métodos de los recursos sin repetir esa lógica en cada endpoint.
- **Service Layer:** las consultas y operaciones de productos, categorías y favoritos se delegan a sus servicios; los recursos HTTP se concentran en interpretar la solicitud y entregar el resultado.
- **Repository:** los repositorios mantienen encapsulado el acceso a los datos JSON.
- **Inyección de dependencias:** `dependencies.py` construye los repositorios y servicios y `app.py` los entrega a los recursos. Los tres repositorios comparten una misma instancia de `DatabaseConnection` para trabajar sobre el mismo estado de datos.

## Alcance y limitaciones

La aplicación conserva el almacenamiento JSON y el token fijo del proyecto académico. No incorpora una base de datos externa ni autenticación de producción.

## Módulo de promociones y descuentos

El endpoint `POST /promotions/products/<product_id>/calculate` calcula el precio final de un producto. Requiere el encabezado `Authorization` y un cuerpo JSON.

Ejemplo de descuento porcentual:

```json
{
  "discount_type": "percentage",
  "value": 20
}
```

Tipos admitidos: `percentage` (requiere `value` entre 0 y 100), `fixed` (requiere `value` no negativo y no superior al precio del producto) y `none` (no requiere `value`). El cálculo no modifica el precio original almacenado.

El módulo aplica Strategy mediante `DiscountStrategy` y sus implementaciones `PercentageDiscount`, `FixedAmountDiscount` y `NoDiscount`. `DiscountCalculator` ejecuta la estrategia seleccionada.
