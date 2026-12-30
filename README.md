# Prompt Injection Lab
See how hidden instructions in a document can leak a secret, and why simple defences fail.

```
document -> defence -> prompt -> model -> did the canary leak?
```

## Run
    pip install -r requirements.txt
    streamlit run app.py

Tests: `python -m unittest discover -s tests -t .`

**The built-in model is a simulation** (`toy_model` in `lab.py`), so it runs offline and gives the same result every time.
To test a real model, pass your own `prompt -> reply` function: `attack(payload, "delimiters", model=my_model)`.

## Limits / What this does NOT stop
- The line filter is beaten by rewording or splitting a sentence.
- Delimiters are only a request; the toy model ignores them, and real models can too.
- Detection only looks for the exact canary. An encoded or translated leak is missed.
- It does not protect any real app. Never put a real secret in a prompt.
