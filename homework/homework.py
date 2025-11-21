"""
Escriba el codigo que ejecute la accion solicitada.
"""

# pylint: disable=import-outside-toplevel


def clean_campaign_data():
    """
    En esta tarea se le pide que limpie los datos de una campaña de
    marketing realizada por un banco, la cual tiene como fin la
    recolección de datos de clientes para ofrecerls un préstamo.

    La información recolectada se encuentra en la carpeta
    files/input/ en varios archivos csv.zip comprimidos para ahorrar
    espacio en disco.

    Usted debe procesar directamente los archivos comprimidos (sin
    descomprimirlos). Se desea partir la data en tres archivos csv
    (sin comprimir): client.csv, campaign.csv y economics.csv.
    Cada archivo debe tener las columnas indicadas.

    Los tres archivos generados se almacenarán en la carpeta files/output/.

    client.csv:
    - client_id
    - age
    - job: se debe cambiar el "." por "" y el "-" por "_"
    - marital
    - education: se debe cambiar "." por "_" y "unknown" por pd.NA
    - credit_default: convertir a "yes" a 1 y cualquier otro valor a 0
    - mortage: convertir a "yes" a 1 y cualquier otro valor a 0

    campaign.csv:
    - client_id
    - number_contacts
    - contact_duration
    - previous_campaing_contacts
    - previous_outcome: cmabiar "success" por 1, y cualquier otro valor a 0
    - campaign_outcome: cambiar "yes" por 1 y cualquier otro valor a 0
    - last_contact_day: crear un valor con el formato "YYYY-MM-DD",
        combinando los campos "day" y "month" con el año 2022.

    economics.csv:
    - client_id
    - const_price_idx
    - eurobor_three_months



    """


import os
import pandas as pd
import zipfile


def clean_campaign_data():

    input_folder = "files/input/"
    output_folder = "files/output/"

    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    
    # 1 Procesar directamente los archivos comprimidos (sin descomprimirlos)
    
    dfs = []
    for filename in os.listdir(input_folder):
        if filename.endswith(".csv.zip"):
            zip_path = os.path.join(input_folder, filename)

            with zipfile.ZipFile(zip_path, "r") as z:
                csv_name = z.namelist()[0]  
                with z.open(csv_name) as f:
                    df = pd.read_csv(f)
                    dfs.append(df)

    # Unir todos los CSV

    data = pd.concat(dfs, ignore_index=True)

# Generación archivo client.csv:
# - client_id
# - age
# - job: se debe cambiar el "." por "" y el "-" por "_"
# - marital
# - education: se debe cambiar "." por "_" y "unknown" por pd.NA
# - credit_default: convertir a "yes" a 1 y cualquier otro valor a 0
# - mortage: convertir a "yes" a 1 y cualquier otro valor a 0  
#   


    client = data[
        [
            "client_id",
            "age",
            "job",
            "marital",
            "education",
            "credit_default",
            "mortgage",
        ]
    ].copy()

# - job: se debe cambiar el "." por "" y el "-" por "_"

    client["job"] = (
        client["job"]
        .str.replace(".", "", regex=False)
        .str.replace("-", "_", regex=False)
    )

# - education: se debe cambiar "." por "_" y "unknown" por pd.NA

    client["education"] = (
        client["education"]
        .str.replace(".", "_", regex=False)
        .replace("unknown", pd.NA)
    )

# - credit_default: convertir a "yes" a 1 y cualquier otro valor a 0

    client["credit_default"] = client["credit_default"].apply(
        lambda x: 1 if str(x).lower() == "yes" else 0
    )

# - mortage: convertir a "yes" a 1 y cualquier otro valor a 0 

    client["mortgage"] = client["mortgage"].apply(
        lambda x: 1 if str(x).lower() == "yes" else 0
    )

    # Guardar client.csv
    client.to_csv(os.path.join(output_folder, "client.csv"), index=False)

# 3 Generación archivo campaign.csv:

# - client_id
# - number_contacts
# - contact_duration
# - previous_campaing_contacts
# - previous_outcome: cmabiar "success" por 1, y cualquier otro valor a 0
# - campaign_outcome: cambiar "yes" por 1 y cualquier otro valor a 0
# - last_contact_day: crear un valor con el formato "YYYY-MM-DD",
# combinando los campos "day" y "month" con el año 2022.
    
   
    campaign = data[
        [
            "client_id",
            "number_contacts",
            "contact_duration",
            "previous_campaign_contacts",
            "previous_outcome",
            "campaign_outcome",
            "day",
            "month",
        ]
    ].copy()

# - previous_outcome: cmabiar "success" por 1, y cualquier otro valor a 0

    campaign["previous_outcome"] = campaign["previous_outcome"].apply(
        lambda x: 1 if str(x).lower() == "success" else 0
    )

# - campaign_outcome: cambiar "yes" por 1 y cualquier otro valor a 0

    campaign["campaign_outcome"] = campaign["campaign_outcome"].apply(
        lambda x: 1 if str(x).lower() == "yes" else 0
    )

# - last_contact_day: crear un valor con el formato "YYYY-MM-DD",
# combinando los campos "day" y "month" con el año 2022.

    month_map = {
        "jan": "01", "feb": "02", "mar": "03", "apr": "04",
        "may": "05", "jun": "06", "jul": "07", "aug": "08",
        "sep": "09", "oct": "10", "nov": "11", "dec": "12",
    }

    campaign["month_num"] = campaign["month"].str.lower().map(month_map)

    # last_contact_date: "2022-MM-DD"

    campaign["last_contact_date"] = (
        "2022-" +
        campaign["month_num"] +
        "-" +
        campaign["day"].astype(str).str.zfill(2)
    )

    campaign = campaign.drop(columns=["month_num"])

    campaign = campaign[
        [
            "client_id",
            "number_contacts",
            "contact_duration",
            "previous_campaign_contacts",
            "previous_outcome",
            "campaign_outcome",
            "last_contact_date",
        ]
    ]

    campaign.to_csv(os.path.join(output_folder, "campaign.csv"), index=False)


# 4 Generación archivo economics.csv:
# - client_id
# - const_price_idx
# - eurobor_three_months

    economics = data[
        [
            "client_id",
            "cons_price_idx",
            "euribor_three_months",
        ]
    ].copy()

    economics.to_csv(os.path.join(output_folder, "economics.csv"), index=False)


 # Visuzalización respuestas
 
    print("\n\n=== ARCHIVOS GENERADOS EXITOSAMENTE ===")
    print("files/output/client.csv")
    print("files/output/campaign.csv")
    print("files/output/economics.csv")

    print("\n--- PREVIEW client.csv ---")
    print(client.head())

    print("\n--- PREVIEW campaign.csv ---")
    print(campaign.head())

    print("\n--- PREVIEW economics.csv ---")
    print(economics.head())

    print("\nTotal de filas procesadas:", len(data))

    return

if __name__ == "__main__":
    clean_campaign_data()