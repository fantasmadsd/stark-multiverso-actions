import unittest

from multiverso import (
    agregar_heroe,
    contar_heroes,
    existe_heroe,
    transferir_heroe,
    obtener_heroes,
    universos,
)


class TestMultiverso(unittest.TestCase):
    def setUp(self):
        """Restaura los universos originales antes de cada prueba."""
        universos.clear()
        universos.update({
            "Tierra-616": ["Iron Man", "Thor", "Hulk"],
            "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
            "Tierra-199999": ["Spider-Man", "Ant-Man"],
            "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
            "Tierra-Mística": ["Doctor Strange", "Wong", "Bruja Escarlata"],
            "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
            "Tierra-Asgard": ["Thor", "Loki", "Valkyrie"],
        })

    def test_contar_heroes(self):
        self.assertEqual(contar_heroes("Tierra-616"), 3)

    def test_obtener_heroes(self):
        self.assertIn("Thor", obtener_heroes("Tierra-616"))

    def test_agregar_heroe(self):
        agregar_heroe("Tierra-616", "Hawkeye")
        self.assertTrue(existe_heroe("Tierra-616", "Hawkeye"))

    def test_evitar_duplicados(self):
        agregar_heroe("Tierra-616", "Thor")
        self.assertEqual(contar_heroes("Tierra-616"), 3)

    def test_universo_inexistente(self):
        self.assertEqual(obtener_heroes("Tierra-999"), [])

    def test_universo_spiderman(self):
        self.assertEqual(contar_heroes("Tierra-120703"), 2)

    def test_universo_mistico(self):
        self.assertEqual(contar_heroes("Tierra-Mística"), 3)

    def test_universo_aracnido(self):
        self.assertEqual(contar_heroes("Tierra-Arácnida"), 2)

    def test_universo_asgard(self):
        self.assertEqual(contar_heroes("Tierra-Asgard"), 3)

    def test_transferir_heroe(self):
        # Caso normal: Thor pasa de Tierra-616 a Tierra-838
        self.assertTrue(transferir_heroe("Tierra-616", "Tierra-838", "Thor"))
        self.assertFalse(existe_heroe("Tierra-616", "Thor"))
        self.assertTrue(existe_heroe("Tierra-838", "Thor"))
        self.assertEqual(contar_heroes("Tierra-616"), 2)

    def test_transferir_a_universo_nuevo(self):
        # Caso límite: el destino no existe y se crea
        self.assertTrue(transferir_heroe("Tierra-199999", "Tierra-Nueva", "Ant-Man"))
        self.assertEqual(obtener_heroes("Tierra-Nueva"), ["Ant-Man"])

    def test_transferir_heroe_ya_presente_en_destino(self):
        # Caso límite: Thor ya está en Asgard, no se duplica
        self.assertTrue(transferir_heroe("Tierra-616", "Tierra-Asgard", "Thor"))
        self.assertEqual(obtener_heroes("Tierra-Asgard").count("Thor"), 1)

    def test_transferir_heroe_inexistente(self):
        # Caso incorrecto: Hulk no está en Tierra-838, no cambia nada
        self.assertFalse(transferir_heroe("Tierra-838", "Tierra-616", "Hulk"))
        self.assertEqual(contar_heroes("Tierra-838"), 2)
        self.assertEqual(contar_heroes("Tierra-616"), 3)

    def test_transferir_al_mismo_universo(self):
        # Caso incorrecto: origen y destino iguales
        self.assertFalse(transferir_heroe("Tierra-616", "Tierra-616", "Thor"))
        self.assertEqual(contar_heroes("Tierra-616"), 3)


if __name__ == "__main__":
    unittest.main()
