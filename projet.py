import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io
from firebase_projet_auth import authenticate_user  # Importer la fonction d'authentification
from PIL import Image
import tensorflow as tf
from tensorflow.keras.models import load_model
from sklearn.preprocessing import StandardScaler
try:
    model = tf.keras.models.load_model('model_sonde.h5',custom_objects={'mse': tf.keras.losses.MeanSquaredError()})
    print("Modèle chargé avec succès !")
except Exception as e:
    print(f"Erreur lors du chargement du modèle : {e}")

st.markdown("""
    <style>
        /* Cibler la sidebar en utilisant [data-testid=stSidebar] */
        [data-testid=stSidebar] {
            background-color: #34495e;  /* Couleur sombre pour la sidebar */
            color:  #34495e;  /* Couleur du texte */
        }
    </style>
""", unsafe_allow_html=True)


def plot_benchmark(df_melted, model, scaler):
    # Normalisation des données (utiliser le même scaler que celui du modèle d'origine)
    X_new_scaled = scaler.fit_transform(df_melted[["Température", "Pression"]].values)

    # Prédiction des erreurs corrigées avec le modèle chargé
    df_melted["Erreur corrigée"] = model.predict(X_new_scaled).flatten()

    # Calcul de la tension ajustée (tension expérimentale - erreur corrigée)
    df_melted["Tension ajustée"] = df_melted["Tension"] - df_melted["Erreur corrigée"]

    # Création du graphique
    plt.figure(figsize=(10, 6))

    # Tracer toutes les courbes pour toutes les pressions sur le même graphique
    for pressure in df_melted["Pression"].unique():
        subset = df_melted[df_melted["Pression"] == pressure]
        
        # Affichage des tensions expérimentales
        plt.plot(subset["Température"], subset["Tension"], label=f"Exp - {pressure} mmHg", marker='o')
        
        # Affichage des tensions ajustées
        plt.plot(subset["Température"], subset["Tension ajustée"], label=f"Corr - {pressure} mmHg", linestyle='--')

    # Ajouter des titres et labels
    plt.title("Tension Expérimentale et Corrigée pour Chaque Pression")
    plt.xlabel("Température (°C)")
    plt.ylabel("Tension (mV)")
    plt.legend()
    plt.grid()

    # Sauvegarder le graphique dans un objet BytesIO pour permettre le téléchargement
    img_buf = io.BytesIO()
    plt.savefig(img_buf, format="png")
    img_buf.seek(0)

    # Afficher le graphique
    plt.show()

    return img_buf





# Vérifier si l'utilisateur est déjà authentifié
if "user" not in st.session_state:
    st.session_state.user = None

# Fonction de navigation pour afficher l'interface de l'option choisie
def load_and_resize(image_path, size=(1000, 1000)):
        img = Image.open(image_path)
        img = img.resize(size)  
        return img

def show_interface(option):
    if option == "La Dérive Thermique":
        #st.title("Votre choix de sonde :")
        st.markdown("""
                    <h1 style='text-align: center; color: #34495e;'>
                        🕹️ Votre choix de sonde :
                    </h1>
                    """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
                   <style>
                   /* Supprimer les marges et agrandir la zone de contenu */
                   .block-container {
                        padding: 40px 40px !important;  /* Haut/Bas: 10px, Gauche/Droite: 40px */
                        max-width: 95% !important;  /* Ajuster la largeur */
                    }
                    /* Justifier le texte */
                    .stMarkdown {
                        text-align: justify;
                    }
                    /* Ajuster les colonnes */
                    .element-container {
                        padding: 0 !important;  
                    }
                    </style>
                    """,
                    unsafe_allow_html=True)
        
        # Téléchargement du fichier Excel
        uploaded_file = st.file_uploader("Téléchargez vos données", type=["xlsx"])
        
        if uploaded_file:
            data = pd.read_excel(uploaded_file)
        
            if "Température (°C)" in data.columns:
                temperatures = data["Température (°C)"]
                
                # Tracer les courbes pour chaque pression
                fig, ax = plt.subplots(figsize=(8, 6))
                
                for col in data.columns[1:]:
                    ax.plot(temperatures, data[col], label=f"Pression = {col} mmHg")
                    tension_at_34 = data[data["Température (°C)"] == 34][col].values[0]
                    ax.axhline(y=tension_at_34, color='gray', linestyle='--', linewidth=1)
                
                ax.set_title("Différence de Tensions (mV) en fonction de la Température (°C) pour différentes Pressions")
                ax.set_xlabel("Température (°C)")
                ax.set_ylabel("Différence de Tensions (mV)")
                ax.legend(title="Pression", loc='best')
                
                st.pyplot(fig)
                
                # Sauvegarder le graphique dans un objet BytesIO pour permettre le téléchargement
                img_buf = io.BytesIO()
                fig.savefig(img_buf, format="png")
                img_buf.seek(0)
                
                st.download_button(
                    label="Télécharger le graphe",
                    data=img_buf,
                    file_name="graphe.png",
                    mime="image/png"
                )
            else:
                st.error("Le fichier doit contenir une colonne 'Température (°C)' en première position.")
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.write("""  
                    ---

                    🔍 **La dérive thermique et son importance :**  
                    La dérive thermique fait référence à la variation des mesures d’un appareil en fonction des changements de température. Plus la dérive moyenne est faible, plus la sonde est considérée comme adéquate pour les applications visées. En effet, une faible dérive signifie que les mesures restent stables et précises malgré les variations de température et de pression.  
                    🔬 À l’inverse, une dérive élevée indique une sensibilité excessive aux conditions environnementales, ce qui peut entraîner des erreurs de mesure et compromettre l’exactitude des résultats.  
                """)

                # Ajouter un espace sous le texte pour aérer
        

    elif option == "CONTEXTE DU PROJET":
        st.markdown("""
                   <style>
                   /* Supprimer les marges et agrandir la zone de contenu */
                   .block-container {
                        padding: 10px 40px !important;  /* Haut/Bas: 10px, Gauche/Droite: 40px */
                        max-width: 95% !important;  /* Ajuster la largeur */
                    }
                    /* Justifier le texte */
                    .stMarkdown {
                        text-align: justify;
                    }
                    /* Ajuster les colonnes */
                    .element-container {
                        padding: 0 !important;  
                    }
                    </style>
                    """,
                    unsafe_allow_html=True)
        st.markdown("""
                    <h1 style='text-align: center; color: #34495e;'>
                        📝 Étude et conception de capteur de pression artérielle implantable
                    </h1>
                    """, unsafe_allow_html=True)

        st.markdown("<br><br>", unsafe_allow_html=True)

        col1, col2 = st.columns([1, 2])

        img1=load_and_resize("photo1.jpg")
        img2=load_and_resize("photo2.jpg")
        
        with col1:
         st.image(img2, use_container_width=True)
         st.markdown("""
            <p style='color:black; font-weight:bold; text-align:center; display:block;'>
            Capteur de pression piézorésistif
            </p>
            """, unsafe_allow_html=True)
         st.image(img1, use_container_width=True)
         st.markdown("""
            <p style='color:black; font-weight:bold; text-align:center; display:block;'>
            Manipulation
            </p>
            """, unsafe_allow_html=True)

        with col2:

                st.write("""
                    ## 📌 **Contexte du projet**  
    
                    **🎓 Master 2 CISE**  
                    *Capteurs Intelligents et Qualité des Systèmes Électroniques*  

                    ### 🎯 **Objectifs**  
                    Les capteurs de pression artérielle biomédicale font l’objet de recherches très actives en médecine. Grâce aux avancées technologiques en miniaturisation, des capteurs peuvent être intégrés sur des animaux de petite taille (souris, rats), facilitant ainsi la détection de maladies cardiovasculaires comme l’hypertension.  

                    L’objectif est de concevoir un capteur miniature fiable et à faible consommation, en compensant les dérives thermiques par une technique analogique, plutôt que numérique, pour limiter la consommation énergétique et le coût.

                    ---

                    📍 **Lieu du projet :** *Département de Physique, UFR Sciences et Techniques*  
                    👨‍🏫 **Encadrant :** Mohammed El Gibari  
                    📧 **Mail :** [Mohammed.el-gibari@univ-nantes.fr](mailto:Mohammed.el-gibari@univ-nantes.fr)  
                    🏢 **Laboratoire :** *IETR / UFR Sciences et Techniques*  
                    """)



    elif option == "Benchmark":
        #st.title("Votre choix de pression :")
        st.markdown("""
                    <h1 style='text-align: center; color: #34495e;'>
                        📉 Votre choix de pression
                    </h1>
                    """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
                   <style>
                   /* Supprimer les marges et agrandir la zone de contenu */
                   .block-container {
                        padding: 40px 40px !important;  /* Haut/Bas: 10px, Gauche/Droite: 40px */
                        max-width: 95% !important;  /* Ajuster la largeur */
                    }
                    /* Justifier le texte */
                    .stMarkdown {
                        text-align: justify;
                    }
                    /* Ajuster les colonnes */
                    .element-container {
                        padding: 0 !important;  
                    }
                    </style>
                    """,
                    unsafe_allow_html=True)
        # Téléchargement des fichiers Excel
        uploaded_files = st.file_uploader("", type=["xlsx"], accept_multiple_files=True)

        # Vérification si des fichiers ont été téléchargés
        if uploaded_files:
            # Stockage des DataFrames
            data_files = [pd.read_excel(file) for file in uploaded_files]

            # Sélection de la pression
            pression = st.selectbox("Choisissez une pression", [0, 50, 100, 150, 200, 250, 300])

            # Détermination de l'index de la colonne à tracer en fonction de la pression
            col_index = [0, 50, 100, 150, 200, 250, 300].index(pression) + 1

            # Création du graphique
            fig, ax = plt.subplots(figsize=(8, 6))

            for i, data in enumerate(data_files):
                if "Température (°C)" in data.columns:
                    temperatures = data["Température (°C)"]
                    if len(data.columns) > col_index:
                        ax.plot(temperatures, data.iloc[:, col_index], label=f"Fichier {i+1}")
                        tension_at_34 = data[data["Température (°C)"] == 34].iloc[:, col_index].values[0]
                        ax.axhline(y=tension_at_34, color='gray', linestyle='--', linewidth=1)
                    else:
                        st.warning(f"Le fichier {i+1} ne contient pas assez de colonnes pour la pression {pression} mmHg.")
                else:
                    st.error(f"Le fichier {i+1} doit contenir une colonne 'Température (°C)' en première position.")

            ax.set_title("Différence de Tensions (mV) en fonction de la Température (°C) pour différentes Pressions")
            ax.set_xlabel("Température (°C)")
            ax.set_ylabel("Différence de Tensions (mV)")
            ax.legend(title="Fichiers", loc='best')

            st.pyplot(fig)

            # Sauvegarder le graphique dans un objet BytesIO pour permettre le téléchargement
            img_buf = io.BytesIO()
            fig.savefig(img_buf, format="png")
            img_buf.seek(0)

            st.download_button(
                label="Télécharger le graphe",
                data=img_buf,
                file_name="graphe.png",
                mime="image/png"
            )
        else:
            st.info("Veuillez télécharger des fichiers pour commencer.")

    elif option == "Solution":

        st.markdown("""
                <h1 style='text-align: center; color: #34495e;'>
                    📉 Résultats des Sondes après Correction du Modèle
                </h1>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Style
        st.markdown("""
               <style>
               .block-container {
                    padding: 40px 40px !important;  
                    max-width: 95% !important;  
                }
               .stMarkdown {
                    text-align: justify;
                }
                .element-container {
                    padding: 0 !important;  
                }
                </style>
                """, unsafe_allow_html=True)

        # Téléchargement du fichier Excel
        uploaded_file = st.file_uploader("Téléchargez votre fichier Excel", type=["xlsx"])

    # Vérification si un fichier a été téléchargé
        if uploaded_file:
                # Chargement du DataFrame à partir du fichier Excel
                df = pd.read_excel(uploaded_file)

                # Prétraitement du DataFrame
                df = df.dropna(axis=1, how='all')  # Supprimer les colonnes vides
                df = df.dropna(subset=["Température (°C)"])  # Supprimer les lignes sans température
                df.rename(columns={"Température (°C)": "Température"}, inplace=True)

                # Conversion des valeurs en numérique
                df = df.apply(pd.to_numeric, errors='coerce')  # Convertir en nombres, mettre NaN si erreur
                df = df.dropna()  # Supprimer les lignes contenant NaN après conversion

                # Réorganiser le dataframe en format 'long' (melt)
                df_melted = df.melt(id_vars=["Température"], var_name="Pression", value_name="Tension")
                df_melted = df_melted.astype({"Température": float, "Pression": float, "Tension": float})

                # Appliquer le modèle et tracer le graphique
                img_buf = plot_benchmark(df_melted, model, StandardScaler())

                # Afficher le graphique dans l'interface
                st.image(img_buf, use_container_width=True)

                # Télécharger le fichier du graphique
                st.download_button(
                    label="Télécharger le graphe",
                    data=img_buf,
                    file_name="courbes_sondes.png",
                    mime="image/png"
                )
        else:
            st.info("Veuillez télécharger un fichier Excel pour commencer.")


# Si l'utilisateur est connecté
if st.session_state.user:
    # Créer le menu latéral
    st.sidebar.image("univ_1.png", use_container_width=True)


    menu_options = ["CONTEXTE DU PROJET", "La Dérive Thermique","Benchmark","Solution"]
    selected_option = st.sidebar.selectbox("💡 MENU", menu_options)

    # Afficher l'interface en fonction de l'option choisie
    show_interface(selected_option)


    # Bouton de déconnexion
    if st.sidebar.button("Se déconnecter"):
        del st.session_state.user
        st.rerun()  # Rafraîchir l'application après la déconnexion
        

else:
    # Interface de connexion
    st.title("Connexion à l'application")

    email = st.text_input("Email")
    password = st.text_input("Mot de passe", type="password")

    if st.button("Se connecter"):
        success, result = authenticate_user(email, password)
        if success:
            st.session_state.user = result  # Mémoriser l'utilisateur dans session_state
            st.success(f"Bienvenue !")
            st.rerun()  # Rafraîchir l'application pour afficher la deuxième interface
        else:
            st.error(f"Erreur : {result}")
