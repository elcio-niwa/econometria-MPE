setwd("C:/Users/elcio/OneDrive - Insper - Instituto de Ensino e Pesquisa/20260324-MPEEc-Trab-Parte2/Superados")
library(readxl)
library(tidyverse)
data<- read_excel("P_Data_Extract_From_Africa_Infrastructure_Railways.xlsx",
                  na="..")

glimpse(data)

data_railways <- data |>  
  filter(`Series Name`=="Transport - Rails: Length of haul freight - average (km)") |>  
  select(c(1,2,10:20)) |> 
  drop_na()

data_tidy <- data_railways |> 
  pivot_longer(cols = c("1995 [YR1995]", "1996 [YR1996]", "1997 [YR1997]",
    "1998 [YR1998]", "1999 [YR1999]", "2000 [YR2000]", "2001 [YR2001]", "2002 [YR2002]",
    "2003 [YR2003]", "2004 [YR2004]", "2005 [YR2005]"), 
    names_to="year",values_to="railway_km")

# https://magnotairone.github.io/intro_r_python/03-dados.html

names(data_railways)

names(data_tidy)

