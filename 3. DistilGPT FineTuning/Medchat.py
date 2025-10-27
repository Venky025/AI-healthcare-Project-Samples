from datasets import load_dataset

Data = load_dataset("ruslanmv/ai-medical-chatbot")

Data = Data.filter(lambda x: x['Patient'] and x['Doctor'])

subset = Data['train'].select(range(25000))

#train_test_split

Train_test = subset.train_test_split(test_size = 0.1, seed = 42)
Train_data = Train_test['train'].filter(lambda x: len(x['Doctor']) > 2)
Test_data = Train_test['test'].filter(lambda x: len(x['Doctor']) > 2)

import torch
torch.cuda.empty_cache()
import os 
os.environ["CUDA_LAUNCH_BLOCKING"] = "1"
from transformers import AutoTokenizer, AutoModelForCausalLM

medchat_tokenizer = AutoTokenizer.from_pretrained("distilgpt2")
medchat_model =AutoModelForCausalLM.from_pretrained("distilgpt2")

medchat_tokenizer.pad_token = medchat_tokenizer.eos_token
print(medchat_model.config.max_position_embeddings)
# since the number is 1024 the max length of tokens the model can take in is 1024
#tokenization 

def tokenizer(examples):
    max_len = 128
    model_inputs = medchat_tokenizer(
        examples["Patient"],
        max_length = max_len,
        truncation =True,
        padding = "max_length"
    )
    with medchat_tokenizer.as_target_tokenizer():
        labels = medchat_tokenizer(
            examples["Doctor"],
            max_length = max_len,
            truncation = True,
            padding = "max_length"
        )
    unk_id = medchat_tokenizer.unk_token_id
    vocab_size = medchat_tokenizer.vocab_size
    pad_id = medchat_tokenizer.pad_token_id
    labels_ids = [
        [l if (l != pad_id and l < vocab_size) else -100 for l in label[: max_len]]
        for label in labels["input_ids"]
    ]
    model_inputs["labels"] = labels_ids
    return model_inputs

tokenized_train = Train_data.map(tokenizer, batched =True)
tokenized_test = Test_data.map(tokenizer, batched = True)

tokenized_train = tokenized_train.filter(lambda x: len(x['labels']) > 2)
tokenized_test = tokenized_test.filter(lambda x: len(x['labels']) > 2)
from transformers import TrainingArguments, Trainer, DataCollatorForLanguageModeling

data_collator = DataCollatorForLanguageModeling(tokenizer= medchat_tokenizer, mlm = False, pad_to_multiple_of= None)
Trainer_args = TrainingArguments(
    output_dir = "Medchat_Blenderbot",
    evaluation_strategy= 'epoch',
    learning_rate= 2e-5,
    per_device_train_batch_size= 8,
    num_train_epochs= 10,
    weight_decay = 0.01,
)

Med_trainer = Trainer(
    model = medchat_model,
    args = Trainer_args,
    train_dataset =tokenized_train,
    eval_dataset = tokenized_test,
    tokenizer = medchat_tokenizer,
    data_collator = data_collator
)
Med_trainer.train()
Med_trainer.save_model("Medical_distillGPT")