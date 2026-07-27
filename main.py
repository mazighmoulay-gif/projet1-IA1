import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Titre
st.title("Analyse du jeu de données Housing en Californie")
st.write("Bienvenue dans mon application qui analyse les donnees.")


df = pd.read_csv("housing.csv")


st.sidebar.title("Menu de donnees")

choix = st.sidebar.selectbox(
    "Choisir une section",
    [
        "Aperçu",
        "Statistiques descriptives",
        "Valeurs manquantes",
        "Histogramme",
        "boite a moustache",
        "Corrélations"
    ]
)


if choix == "Aperçu":

    st.subheader("Aperçu des données")
    st.dataframe(df.head())

    st.subheader("Dimensions")
    st.write(df.shape)

    st.subheader("Colonnes")
    st.write(df.columns)


elif choix == "Statistiques descriptives":

    st.subheader("Statistiques descriptives")
    st.dataframe(df.describe())

    st.subheader("Moyenne")
    st.dataframe(df.mean(numeric_only=True).to_frame("Moyenne"))

    st.subheader("Médiane")
    st.dataframe(df.median(numeric_only=True).to_frame("Médiane"))

    st.subheader("Mode")
    st.dataframe(df.mode())

    st.subheader("Variance")
    st.dataframe(df.var(numeric_only=True).to_frame("Variance"))

    st.subheader("Écart-type")
    st.dataframe(df.std(numeric_only=True).to_frame("Écart-type"))

    st.subheader("Minimum")
    st.dataframe(df.min(numeric_only=True).to_frame("Minimum"))

    st.subheader("Maximum")
    st.dataframe(df.max(numeric_only=True).to_frame("Maximum"))

elif choix == "Valeurs manquantes":

    st.subheader("Valeurs manquantes")
    st.dataframe(df.isnull().sum().to_frame("Nombre"))


elif choix == "Histogramme":

    st.subheader("Histogramme")

    plt.figure(figsize=(8,5))
    plt.hist(df["median_house_value"], bins=30)
    plt.title("Distribution du prix des maisons")
    plt.xlabel("Prix des maisons")
    plt.ylabel("Fréquence")

    st.pyplot(plt)


elif choix == "boite a moustache":

    st.subheader("boite a moustache")

    plt.figure(figsize=(8,5))
    plt.boxplot(df["median_house_value"].dropna())
    plt.title("boite a moustache du prix des maisons")

    st.pyplot(plt)


elif choix == "Correlations":

    st.subheader("Matrice de corrélation")

    corr = df.corr(numeric_only=True)

    st.dataframe(corr)

    plt.figure(figsize=(10,8))
    sns.heatmap(corr, annot=True, cmap="summer", fmt=".2f")

    st.pyplot(plt)