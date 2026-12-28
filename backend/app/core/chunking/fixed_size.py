from dataclasses import dataclass
from app.core.document_readers.plain_text import DocumentContent
from app.core.chunking.config import FixedSizeChunkerSettings


lorem = """El movimiento silencioso de las ciudades al amanecer transforma por completo la percepción del espacio urbano. Antes de que comience el tráfico habitual, las plazas vacías y las fachadas iluminadas por las primeras luces ofrecen una calma poco frecuente. En esos minutos breves, el sonido de los pasos sobre la acera y el aroma recién hecho de las panaderías marcan el inicio de la jornada laboral.
A medida que avanza la mañana, los ritmos cambian y cada barrio recupera su actividad característica. Los comercios levantan sus persianas metálicas, los mercados organizan sus puestos de fruta fresca y el transporte público conecta los extremos de la metrópoli con precisión constante. Esta coreografía cotidiana permite que miles de personas coincidan en tiempo y lugar sin apenas detenerse a observar el entorno.
Cuando cae la tarde, la luz cálida de las farolas devuelve a las calles un ambiente más pausado y acogedor. Las terrazas se llenan de conversaciones tranquilas mientras el cielo adquiere tonos violetas sobre los tejados. Así se cierra un ciclo diario que se repite con ligeras variaciones, recordando la importancia de encontrar equilibrio entre la prisa diaria y el descanso necesario."""


@dataclass
class Chunk:
    document: DocumentContent
    content: str
    index: int = 0

class FixedSizeChunker:
    def __init__(self, settings: FixedSizeChunkerSettings):
        self.chunk_size = settings.chunk_size
        self.overlap = settings.overlap

    def generate_chunks(self, document_content: DocumentContent) -> list[Chunk]:
        chunks = [{"document": document_content, "content": document_content.content[current_position: current_position + self.chunk_size], "index": index} for index, current_position in enumerate(range(0, len(document_content.content), self.chunk_size))]
        return chunks