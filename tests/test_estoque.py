import unittest

from app import (
    cadastrar_item,
    consultar_estoque,
    registrar_entrada,
    registrar_saida,
)


class TestEstoque(unittest.TestCase):
    def setUp(self):
        self.estoque = {}
        cadastrar_item(self.estoque, "P001", "Filtro de óleo", 10)

    def test_cadastrar_item(self):
        item = cadastrar_item(self.estoque, "P002", "Pastilha de freio", 5)
        self.assertEqual(item["quantidade"], 5)

    def test_cadastro_sem_codigo_ou_nome(self):
        with self.assertRaises(ValueError):
            cadastrar_item(self.estoque, "", "Peça")
        with self.assertRaises(ValueError):
            cadastrar_item(self.estoque, "P003", "")

    def test_cadastro_codigo_duplicado(self):
        with self.assertRaises(ValueError):
            cadastrar_item(self.estoque, "P001", "Outro item")

    def test_cadastro_quantidade_inicial_invalida(self):
        for quantidade in (-1, 1.5, "3"):
            with self.subTest(quantidade=quantidade):
                with self.assertRaises(ValueError):
                    cadastrar_item(self.estoque, "P009", "Peça", quantidade)

    def test_registrar_entrada(self):
        self.assertEqual(registrar_entrada(self.estoque, "P001", 3), 13)

    def test_entrada_item_inexistente(self):
        with self.assertRaises(ValueError):
            registrar_entrada(self.estoque, "X", 2)

    def test_entrada_quantidade_invalida(self):
        for quantidade in (0, -1, 2.5):
            with self.subTest(quantidade=quantidade):
                with self.assertRaises(ValueError):
                    registrar_entrada(self.estoque, "P001", quantidade)

    def test_registrar_saida(self):
        self.assertEqual(registrar_saida(self.estoque, "P001", 4), 6)

    def test_saida_item_inexistente(self):
        with self.assertRaises(ValueError):
            registrar_saida(self.estoque, "X", 1)

    def test_saida_quantidade_invalida(self):
        for quantidade in (0, -1, 2.5):
            with self.subTest(quantidade=quantidade):
                with self.assertRaises(ValueError):
                    registrar_saida(self.estoque, "P001", quantidade)

    def test_saida_com_estoque_insuficiente(self):
        with self.assertRaises(ValueError):
            registrar_saida(self.estoque, "P001", 11)

    def test_consultar_item(self):
        item = consultar_estoque(self.estoque, "P001")
        self.assertEqual(item["nome"], "Filtro de óleo")
        self.assertEqual(item["quantidade"], 10)

    def test_consultar_item_inexistente(self):
        with self.assertRaises(ValueError):
            consultar_estoque(self.estoque, "X")

    def test_listar_estoque(self):
        itens = consultar_estoque(self.estoque)
        self.assertEqual(len(itens), 1)
        self.assertEqual(itens[0]["codigo"], "P001")


if __name__ == "__main__":
    unittest.main()
