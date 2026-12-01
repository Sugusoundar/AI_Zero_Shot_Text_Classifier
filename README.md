# Day 02 – AI Zero-Shot Text Classifier 🚀

## Project Overview
An AI-powered text classification application that categorizes text into user-defined categories without task-specific model training.

## Objective
Build a flexible text classifier using Hugging Face Transformers and the pretrained BART Large MNLI model.

## Tech Stack
- Python
- Google Colab
- PyTorch
- Hugging Face Transformers
- BART Large MNLI

## Key Concepts Learned
1. Zero-Shot Learning
2. Natural Language Inference (NLI)
3. Transformer Architecture
4. Candidate Labels
5. Text Classification
6. Model Inference and Ranking Scores

## How It Works
1. User provides a text sentence.
2. User defines possible classification categories.
3. The model evaluates the sentence against category hypotheses.
4. The model ranks the candidate labels.
5. The highest-ranked label is returned.


## Example Input

```text
India won the cricket match yesterday.
```

## Candidate Labels

```python
[
    "Technology",
    "Sports",
    "Education",
    "Business",
    "Entertainment"
]
```

## Expected Prediction

```text
Best Category: Sports
```

## Applications
- Automatic email categorization
- Customer support ticket routing
- News classification
- Document organization
- Content moderation

## Learning Outcome
Learned how to use Natural Language Inference and pretrained Transformers for flexible classification without task-specific training.
