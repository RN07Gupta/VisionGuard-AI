import re
import pandas as pd
import matplotlib.pyplot as plt

# Checkpoint folder
checkpoint_dir = MODEL_DIR / "checkpoints"

# Find and sort all 20 checkpoints
checkpoint_files = list(checkpoint_dir.glob("epoch_*.weights.h5"))

checkpoint_files.sort(
    key=lambda x: int(re.search(r"epoch_(\d+)", x.name).group(1))
)

print("Total checkpoints:", len(checkpoint_files))

# Preserve the current model weights
original_weights = model.get_weights()

results = []

try:
    for checkpoint_path in checkpoint_files:

        epoch = int(
            re.search(r"epoch_(\d+)", checkpoint_path.name).group(1)
        )

        print(f"Evaluating training data: Epoch {epoch}/20")

        # Load checkpoint weights
        model.load_weights(checkpoint_path)

        # Evaluate on training dataset
        train_loss, train_accuracy = model.evaluate(
            train_dataset,
            verbose=1
        )

        results.append({
            "epoch": epoch,
            "train_loss": train_loss,
            "train_accuracy": train_accuracy
        })

        # Save after every checkpoint
        pd.DataFrame(results).to_csv(
            MODEL_DIR / "initial_training_metrics.csv",
            index=False
        )

finally:
    # Restore original model weights
    model.set_weights(original_weights)

training_df = pd.DataFrame(results)

display(training_df)

import pandas as pd

training_df = pd.read_csv(
    MODEL_DIR / "initial_training_metrics.csv"
)

validation_df = pd.read_csv(
    MODEL_DIR / "initial_validation_metrics.csv"
)

combined_df = pd.merge(
    training_df,
    validation_df,
    on="epoch"
)

display(combined_df)

combined_df.to_csv(
    MODEL_DIR / "initial_combined_metrics.csv",
    index=False
)

plt.figure(figsize=(10, 6))

plt.plot(
    combined_df["epoch"],
    combined_df["train_accuracy"],
    marker="o",
    label="Training Accuracy"
)

plt.plot(
    combined_df["epoch"],
    combined_df["val_accuracy"],
    marker="o",
    label="Validation Accuracy"
)

plt.title("Training vs Validation Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.xticks(combined_df["epoch"])
plt.legend()
plt.grid()
plt.savefig(
    MODEL_DIR / "training_validation_accuracy.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

plt.figure(figsize=(10, 6))

plt.plot(
    combined_df["epoch"],
    combined_df["train_loss"],
    marker="o",
    label="Training Loss"
)

plt.plot(
    combined_df["epoch"],
    combined_df["val_loss"],
    marker="o",
    label="Validation Loss"
)

plt.title("Training vs Validation Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.xticks(combined_df["epoch"])
plt.legend()
plt.grid()
plt.savefig(
    MODEL_DIR / "training_validation_loss.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# So firstly I run this and then after

import re
import pandas as pd

fine_tune_checkpoint_dir = (
    MODEL_DIR / "fine_tune_checkpoints"
)

fine_tune_files = list(
    fine_tune_checkpoint_dir.glob("epoch_*.weights.h5")
)

fine_tune_files.sort(
    key=lambda x: int(
        re.search(r"epoch_(\d+)", x.name).group(1)
    )
)

print("Fine-tuning checkpoints:", len(fine_tune_files))

original_weights = model.get_weights()

fine_tune_results = []

try:
    for checkpoint_path in fine_tune_files:

        epoch = int(
            re.search(r"epoch_(\d+)", checkpoint_path.name).group(1)
        )

        print(f"Evaluating fine-tuning epoch {epoch}/10")

        model.load_weights(checkpoint_path)

        train_loss, train_accuracy = model.evaluate(
            train_dataset,
            verbose=1
        )

        val_loss, val_accuracy = model.evaluate(
            val_dataset,
            verbose=1
        )

        fine_tune_results.append({
            "epoch": epoch,
            "train_loss": train_loss,
            "train_accuracy": train_accuracy,
            "val_loss": val_loss,
            "val_accuracy": val_accuracy
        })

        pd.DataFrame(fine_tune_results).to_csv(
            MODEL_DIR / "fine_tuning_metrics.csv",
            index=False
        )

finally:
    model.set_weights(original_weights)

fine_tuning_df = pd.DataFrame(fine_tune_results)

display(fine_tuning_df)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))

plt.plot(
    fine_tuning_df["epoch"],
    fine_tuning_df["train_accuracy"],
    marker="o",
    label="Training Accuracy"
)

plt.plot(
    fine_tuning_df["epoch"],
    fine_tuning_df["val_accuracy"],
    marker="o",
    label="Validation Accuracy"
)

plt.title("Fine-Tuning: Training vs Validation Accuracy")
plt.xlabel("Fine-Tuning Epoch")
plt.ylabel("Accuracy")
plt.xticks(fine_tuning_df["epoch"])
plt.legend()
plt.grid()

plt.savefig(
    MODEL_DIR / "fine_tuning_accuracy.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

plt.figure(figsize=(10, 6))

plt.plot(
    fine_tuning_df["epoch"],
    fine_tuning_df["train_loss"],
    marker="o",
    label="Training Loss"
)

plt.plot(
    fine_tuning_df["epoch"],
    fine_tuning_df["val_loss"],
    marker="o",
    label="Validation Loss"
)

plt.title("Fine-Tuning: Training vs Validation Loss")
plt.xlabel("Fine-Tuning Epoch")
plt.ylabel("Loss")
plt.xticks(fine_tuning_df["epoch"])
plt.legend()
plt.grid()

plt.savefig(
    MODEL_DIR / "fine_tuning_loss.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# And at the end which graphs i can get