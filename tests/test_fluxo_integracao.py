import unittest

from app import cadastrar_item, consultar_estoque, registrar_entrada, registrar_saida


class TestFluxoIntegracaoEstoque(unittest.TestCase):
    def test_fluxo_completo_de_movimentacao(self):
        estoque = {}

        cadastrar_item(estoque, "BUS-001", "Filtro de ar", 8)
        registrar_entrada(estoque, "BUS-001", 5)
        registrar_saida(estoque, "BUS-001", 4)

        resultado = consultar_estoque(estoque, "BUS-001")

        self.assertEqual(resultado["nome"], "Filtro de ar")
        self.assertEqual(resultado["quantidade"], 9)


if __name__ == "__main__":
    unittest.main()
