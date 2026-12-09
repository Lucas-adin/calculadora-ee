import unittest
from itertools import product
from unittest.mock import patch
from app import app


class TestCenarios(unittest.TestCase):

    def test_243_cenarios(self):
        perguntas = [
            "dados",
            "transparencia",
            "vies",
            "seguranca",
            "supervisao"
        ]

        pontos = {
            "sim": 0,
            "parcial": 1,
            "nao": 2
        }

        cliente = app.test_client()
        quantidade = 0

        with patch("app.salvar_avaliacao") as salvar:
            for combinacao in product(pontos, repeat=5):
                with self.subTest(respostas=combinacao):
                    respostas = dict(zip(perguntas, combinacao))
                    total = sum(pontos[r] for r in combinacao)

                    if total <= 3:
                        nivel = "Baixo"
                    elif total <= 6:
                        nivel = "Médio"
                    else:
                        nivel = "Alto"

                    resposta = cliente.post(
                        "/calcular", data=respostas
                    )

                    self.assertEqual(resposta.status_code, 200)
                    salvar.assert_called_with(
                        respostas, total, nivel
                    )

                    quantidade += 1

        self.assertEqual(quantidade, 243)
        print("243 cenarios validados com sucesso!")


if __name__ == "__main__":
    unittest.main()
