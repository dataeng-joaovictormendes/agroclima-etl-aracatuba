cidade = "Araçatuba"
cultura = "cana-de-açúcar"
dias_previsao = 7
print(f"Projeto AgroClima: {cidade}, cultura {cultura}, previsão de {dias_previsao} dias:")

import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=-21.207&longitude=-50.432&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=America%2FSao_Paulo"
resposta = requests.get(url)
dados_brutos = resposta.json()
print(dados_brutos["daily"])

import pandas as pd

df = pd.DataFrame(dados_brutos["daily"])

df = df.rename(columns={
    "time": "data",
    "temperature_2m_max": "temp_maxima",
    "temperature_2m_min": "temp_minima",
    "precipitation_sum": "chuva_mm"


})

temp_media = df["temp_maxima"].mean()
chuva_total = df["chuva_mm"].sum()
dia_mais_quente = df.loc[df["temp_maxima"].idxmax(), "data"]
print(f"Temperatura máxima/média da semana: {temp_media:.1f} °C")
print(f"Chuva total da semana: {chuva_total:.1f} mm")
print(f"Dia mais quente: {dia_mais_quente}")

df.to_csv("data/silver/clima_araçatuba.csv", index=False)
print("Arquivo silver salvo!")

import json

with open("data/bronze/clima_araçatuba.json", "w") as arquivo:
    json.dump(dados_brutos, arquivo)

resumo = pd.DataFrame([{
    "cidade": cidade,
    "cultura": cultura,
    "temp_maxima_media":round(temp_media, 1),
    "chuva_total_mm": round(chuva_total, 1),
    "dia_mais_quente": dia_mais_quente
}])
resumo.to_csv("data/gold/resumo_semana_gold.csv", index=False)
print("Bronze e gold, salvos!")





