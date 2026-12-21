import pandas as pd 
import os

from utils import normalise_text, run_with_animation
from model import train_model
from extractor import extract_otp

def load_dataset():
    path = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(
        path,"..","dataset","OTP_dataset.csv")

    return pd.read_csv(dataset_path, dtype={"expected_otp": str}, keep_default_na=False)

def classify_result(expected_otp, extracted_otp):

    expected_missing = pd.isna(expected_otp) or str(expected_otp).strip() == ''
    extracted_missing = pd.isna(extracted_otp) or str(extracted_otp).strip() == ''

    if expected_missing and extracted_missing:
        return True

    if expected_missing or extracted_missing:
        return False

    return normalise_text(expected_otp) == normalise_text(extracted_otp)

def save_results_to_csv(correct_cases, failed_cases):
    path = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(path,"..","outputs")

    os.makedirs(output_path, exist_ok=True)

    correct_df = pd.DataFrame(correct_cases,columns=['msg', 'otp'])
    failed_df = pd.DataFrame(failed_cases,columns=['msg', 'expected_otp', 'extracted_otp'])

    correct_df.to_csv(output_path + "/correct_cases.csv", index=False)
    failed_df.to_csv(output_path + "/failed_cases.csv", index=False)

def main():
    # 1. Load dataset
    dataset = load_dataset()
    print("======== Dataset loaded ========\n\n")

    print("\n===== DEBUGGING DATASET =====")

    print("Dataset shape:", dataset.shape)
    print("Expected OTP null values:", dataset['expected_otp'].isna().sum())
    print("Expected OTP empty strings:", (dataset['expected_otp'] == '').sum())

    print("\nFirst 10 expected OTP values:")
    for value in dataset['expected_otp'].head(10):
        print(repr(value), type(value))

    print("=============================\n")

    # 2. Train model
    print("======== Training model ========")
    model = run_with_animation(train_model, dataset)

    # 3. Iterate through messages
    correct_cases = []
    failed_cases = []

    for _, row in dataset.iterrows():
        message = row['text']
        expected_otp = row['expected_otp']

        extracted_otp = extract_otp(message, model)

        if(classify_result(expected_otp, extracted_otp)):
            correct_cases.append((message, extracted_otp))
        else:
            failed_cases.append((message, expected_otp, extracted_otp))

    # 4. Save results to CSV
    save_results_to_csv(correct_cases, failed_cases)

    print("\n\n===================== EXTRACTION COMPLETED =====================")
    print("Total messages:", len(dataset))
    print("Correct cases:", len(correct_cases))
    print("Failed cases:", len(failed_cases))
    print(f"Passed rate: {len(correct_cases) / len(dataset) * 100:.2f}%")
    print("================================================================")

if __name__ == "__main__":
    main()