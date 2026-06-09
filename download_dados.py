"""
Download de dados do Banco Mundial (wbgapi) para a Parte 2.
Indicadores ferroviarios e socioeconomicos de paises africanos.
"""

import os
import pandas as pd
import wbgapi as wb

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ==============================================================
# Indicadores
# ==============================================================
indicators = [
    'IS.RRS.TOTL.KM',       # Rail lines (route-km)
    'IS.RRS.PASG.KM',       # Passengers (million pkm)
    'IS.RRS.GOOD.MT.K6',    # Goods (million tkm)
    'NY.GDP.PCAP.CD',       # GDP per capita (US$)
    'NY.GDP.MKTP.CD',       # GDP (US$)
    'SP.POP.TOTL',          # Population
    'NE.TRD.GNFS.ZS',       # Trade (% GDP)
    'SP.URB.TOTL.IN.ZS',    # Urban population (%)
]

# ==============================================================
# Paises
# ==============================================================
# SSF (48 paises) + Norte da Africa (MNA, adicionados manualmente)
ssa_countries = list(wb.region.members('SSF'))
north_africa = ['DZA', 'EGY', 'LBY', 'MAR', 'TUN', 'SDN']
all_countries = ssa_countries + north_africa

print(f'Paises: {len(all_countries)} (SSF: {len(ssa_countries)}, Norte: {len(north_africa)})')
print(f'Periodo: 1990-2022 | Indicadores: {len(indicators)}')
print()

# ==============================================================
# Download via API
# ==============================================================
print('Baixando Africa Subsaariana...')
df_ssa = wb.data.DataFrame(
    indicators, economy=ssa_countries,
    time=range(1990, 2023), labels=True, columns='series'
)
print(f'  -> {len(df_ssa)} obs.')

print('Baixando Norte da Africa...')
df_na = wb.data.DataFrame(
    indicators, economy=north_africa,
    time=range(1990, 2023), labels=True, columns='series'
)
print(f'  -> {len(df_na)} obs.')

# ==============================================================
# Agregacao e filtro
# ==============================================================
df_all = pd.concat([df_ssa, df_na])
print(f'\nTotal: {len(df_all)} obs., {df_all["Country"].nunique()} paises')

df_all.to_csv('dados_wb_africa.csv', index=True)
print('Salvo: dados_wb_africa.csv')

# Filtro: apenas obs. com malha ferroviaria
df_rail = df_all[df_all['IS.RRS.TOTL.KM'].notna()].copy()
print(f'Filtrado (malha != NaN): {len(df_rail)} obs., {df_rail["Country"].nunique()} paises')

df_rail.to_csv('dados_rail_africa.csv', index=True)
print('Salvo: dados_rail_africa.csv')

# ==============================================================
# Resumo
# ==============================================================
year_col = df_rail['Time'] if 'Time' in df_rail.columns else df_rail.index.get_level_values('time')
years = year_col.str.replace('YR', '').astype(int)
print(f'\nPeriodo efetivo: {years.min()}-{years.max()}')

print('Completude:')
for code in indicators:
    n = df_rail[code].notna().sum()
    print(f'  {code:25s}  {n:>4} ({100*n/len(df_rail):.0f}%)')
