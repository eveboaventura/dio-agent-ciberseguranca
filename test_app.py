import unittest
from unittest.mock import Mock
from app import exemplo, localizar


class TestConsulta(unittest.TestCase):

    # Prepara o banco de dados temporário
    def setUp(self):
        self.banco = exemplo()
        self.addCleanup(self.banco.close)

    # Verifica nomes com apóstrofo
    def test_apostrofo(self):
        self.assertEqual(
            localizar(self.banco, "D'Ávila"), (1,)
        )

    # Verifica cadastro inexistente
    def test_ausente(self):
        self.assertIsNone(
            localizar(self.banco, "Bia")
        )

    # Verifica entrada vazia
    def test_vazio(self):
        self.assertIsNone(
            localizar(self.banco, "")
        )

    # Verifica a separação entre SQL e parâmetros
    def test_parametro_separado(self):
        banco = Mock()

        localizar(banco, "D'Ávila")

        banco.execute.assert_called_once_with(
            "SELECT id FROM usuarios WHERE nome = ?",
            ("D'Ávila",)
        )


if __name__ == "__main__":
    unittest.main()
