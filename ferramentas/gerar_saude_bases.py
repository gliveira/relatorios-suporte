#!/usr/bin/env python3
"""Gera saude-bases.html a partir do CSV extraído do Eduq Flow.

Uso: python3 ferramentas/gerar_saude_bases.py bases.csv AAAA-MM-DD
  bases.csv  : colunas dominio, consultada, boletos_30d, ultimo_boleto,
               matriculas_23_30d, ultima_matricula_23, matriculas_156_30d,
               ultima_matricula_156, operadores_ativos,
               operadores_com_atividade_30d, ultima_fatura, observacao
               (uma coluna quem_teve_atividade, se existir, é ignorada:
               nomes de operadores não vão para a página pública)
  AAAA-MM-DD : data da extração (fim do período de 30 dias)
"""
import csv, json, sys
from datetime import date, timedelta
from html import escape
from pathlib import Path

CAMPOS = ["dominio", "consultada", "boletos_30d", "ultimo_boleto", "matriculas_23_30d",
          "ultima_matricula_23", "matriculas_156_30d", "ultima_matricula_156",
          "operadores_ativos", "operadores_com_atividade_30d", "ultima_fatura", "observacao"]

def main():
    origem, data_ref = sys.argv[1], date.fromisoformat(sys.argv[2])
    inicio = data_ref - timedelta(days=30)
    linhas = []
    with open(origem, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            linhas.append({k: (r.get(k) or "") for k in CAMPOS})
    modelo = (Path(__file__).parent / "modelo_saude_bases.html").read_text(encoding="utf-8")
    html = (modelo
            .replace("__DADOS__", json.dumps(linhas, ensure_ascii=False).replace("</", "<\\/"))
            .replace("__DATA_REF__", data_ref.isoformat())
            .replace("__PERIODO__", escape(f"{inicio:%d/%m/%Y} a {data_ref:%d/%m/%Y}")))
    destino = Path(__file__).resolve().parent.parent / "saude-bases.html"
    destino.write_text(html, encoding="utf-8")
    print(f"Gerado {destino} com {len(linhas)} bases")

if __name__ == "__main__":
    main()
