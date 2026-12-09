import unittest
import tempfile
import os
import database


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.banco_original = database.BANCO
        database.BANCO = os.path.join(
            self.pasta.name, "teste.db"
        )

        self.respostas = {
            "dados": "sim",
            "transparencia": "parcial",
            "vies": "nao",
            "seguranca": "sim",
            "supervisao": "parcial"
        }

    def tearDown(self):
        database.BANCO = self.banco_original
        self.pasta.cleanup()

    def test_criar_banco(self):
        database.criar_banco()
        self.assertTrue(
            os.path.exists(database.BANCO)
        )

    def test_salvar_avaliacao(self):
        database.salvar_avaliacao(
            self.respostas, 4, "Médio"
        )

        registros = database.consultar_avaliacoes()
        self.assertEqual(len(registros), 1)

    def test_pontuacao(self):
        database.salvar_avaliacao(
            self.respostas, 4, "Médio"
        )

        registros = database.consultar_avaliacoes()
        self.assertEqual(
            registros[0]["pontuacao"], 4
        )

    def test_classificacao(self):
        database.salvar_avaliacao(
            self.respostas, 4, "Médio"
        )

        registros = database.consultar_avaliacoes()
        self.assertEqual(
            registros[0]["nivel"], "Médio"
        )

    def test_banco_vazio(self):
        self.assertEqual(
            database.consultar_avaliacoes(), []
        )


if __name__ == "__main__":
    unittest.main()
