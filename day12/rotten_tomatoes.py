from datasets import load_dataset, Dataset, DatasetDict

print ("---Drill 1: loading and inspecting data---")

dataset = load_dataset("cornell-movie-review-data/rotten_tomatoes")

print("Dataset Container Overview")
print(dataset)

print("\nAvailable split names: ", list(dataset.keys()))
print("Number of Training Reviews:", len(dataset["train"]))
print("Sample Record 1:", dataset["train"][0])

#def keep_long_reviews(example):
 #   words = example["text"].split()
  #  return len(words) > 10

keep_long_reviews = lambda example: len(example["text"].split()) > 10

filtered_dataset = dataset.filter(keep_long_reviews)

original_count = len(dataset["train"])
filtered_count = len(filtered_dataset["train"])

print(f"original row count: {original_count}")
print(f"filtered row count: {filtered_count}")

#taking training data as our starting pool
raw_data = dataset["train"]

#step 1: split into 80%  train and 20% temporary test/validaition tool (seed = 42 for reproducibility)
train_test_split = raw_data.train_test_split(test_size=0.2, seed=42)

val_test_split = train_test_split["test"].train_test_split(test_size=0.5, seed = 42)

final_splits = DatasetDict({
    "train":train_test_split["train"],
    "validaiton":val_test_split["train"]
})