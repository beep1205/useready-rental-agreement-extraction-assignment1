import pandas as pd

ground_truth = pd.read_csv("data/train.csv")
predictions = pd.read_csv("predictions_train.csv")

ground_truth["File Name"] = ground_truth["File Name"].astype(str).str.strip()
predictions["File Name"] = predictions["File Name"].astype(str).str.strip()

field_mapping = {
    "Aggrement Value": "Agreement Value",
    "Aggrement Start Date": "Agreement Start Date",
    "Aggrement End Date": "Agreement End Date",
    "Renewal Notice (Days)": "Renewal Notice (Days)",
    "Party One": "Party One",
    "Party Two": "Party Two"
}

for gt_field, pred_field in field_mapping.items():

    print(f"\n===== {gt_field} =====")

    for _, gt_row in ground_truth.iterrows():

        filename = gt_row["File Name"]

        pred_match = predictions[
            predictions["File Name"] == filename
        ]

        if pred_match.empty:
            continue

        gt_value = str(gt_row[gt_field]).strip()
        pred_value = str(pred_match.iloc[0][pred_field]).strip()

        if gt_value.lower() != pred_value.lower():

            print(f"\nFile: {filename}")
            print(f"GT   : {gt_value}")
            print(f"PRED : {pred_value}")