import tempfile
import unittest
from pathlib import Path

from server import calcular_presupuesto, inspeccionar_archivo


class ServerTests(unittest.TestCase):
    def test_presupuesto(self):
        result = calcular_presupuesto(10, 50)
        self.assertEqual(result["total_usd"], 575.0)
        self.assertEqual(result["contingencia_usd"], 75.0)

    def test_presupuesto_invalido(self):
        for args in [(-5, 50), (10, 0), (10, 50, 101)]:
            with self.assertRaises(ValueError):
                calcular_presupuesto(*args)

    def test_archivo(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ejemplo.txt"
            path.write_text("uno\ndos\n", encoding="utf-8")
            result = inspeccionar_archivo(str(path))
            self.assertEqual(result["total_lineas"], 2)
            self.assertEqual(result["tamano_bytes"], 8)

    def test_archivo_inexistente(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                inspeccionar_archivo(str(Path(directory) / "ausente.txt"))


if __name__ == "__main__":
    unittest.main()
