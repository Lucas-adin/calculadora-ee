import unittest
import tempfile
import os
import database

from app import app


class TestDashboard(unittest.TestCase):

    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.banco_original = database.BANCO
        database.BANCO = os.path.join(
            self.pasta.name, "teste.db"
        )

        database.criar_banco()
        self.client = app.test_client()

    def tearDown(self):
        database.BANCO = self.banco_original
        self.pasta.cleanup()

    def inserir_avaliacoes(self):
        for resposta in ["sim", "parcial", "nao"]:
            dados = {
                campo: resposta
                for campo in [
                    "dados",
                    "transparencia",
                    "vies",
                    "seguranca",
                    "supervisao"
                ]
            }

            resultado = self.client.post(
                "/calcular", data=dados
            )

            self.assertEqual(resultado.status_code, 200)

    def test_dashboard_abre(self):
        resposta = self.client.get("/dashboard")
        self.assertEqual(resposta.status_code, 200)

    def test_banco_vazio(self):
        self.assertEqual(database.contar_avaliacoes(), 0)

        resposta = self.client.get("/dashboard")

        self.assertIn(
            "Nenhuma avaliação registrada.",
            resposta.get_data(as_text=True)
        )

    def test_total_avaliacoes(self):
        self.inserir_avaliacoes()
        self.assertEqual(database.contar_avaliacoes(), 3)

    def test_media_pontuacoes(self):
        self.inserir_avaliacoes()
        self.assertEqual(database.media_pontuacoes(), 5.0)

    def test_distribuicao_riscos(self):
        self.inserir_avaliacoes()

        self.assertEqual(
            database.resumo_riscos(),
            {
                "Baixo": 1,
                "Médio": 1,
                "Alto": 1
            }
        )


if __name__ == "__main__":
    unittest.main()
