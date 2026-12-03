from pydantic import BaseModel, Field, ConfigDict


class Consulta(BaseModel):
    # Quita los espacios al inicio y al final antes de validar.
    model_config = ConfigDict(str_strip_whitespace=True)

    proyecto_id: str = Field(
        pattern=r"^PRJ-[0-9]{3}$",
        description="Identificador del proyecto con formato PRJ-000.",
        examples=["PRJ-001"],
    )
    pregunta: str = Field(
        min_length=3,
        max_length=500,
        description="Pregunta sobre el proyecto, entre 3 y 500 caracteres.",
        examples=["¿Qué acción recomiendas para resolver el bloqueo?"],
    )


class Respuesta(BaseModel):
    hallazgos: list[str] = Field(description="Hallazgos respaldados por las fuentes, o aviso de información insuficiente.")
    recomendaciones: list[str] = Field(description="Acciones sugeridas con citas numeradas. Vacía si no hay evidencia.")
    fuentes: list[str] = Field(description="Fuentes utilizadas, en el orden de las citas [1], [2], etc.")


class CampoInvalido(BaseModel):
    campo: str = Field(description="Campo que no cumple la regla.")
    problema: str = Field(description="Regla que se no se cumple.")


class ErrorRespuesta(BaseModel):
    codigo: str = Field(description="Código estable del error.")
    mensaje: str = Field(description="Explicación del error.")
    campos: list[CampoInvalido] | None = Field(
        default=None, description="Detalle por campo, si corresponde."
    )
