# PromptBench ERP

Compare two invoice extraction prompts with field-level regression tests.

Evaluate exact matches after trimming whitespace and folding case. Missing fields count as errors. The offline fixture contains simulated outputs, including a deliberate regression. Model mode replaces both candidates with live predictions. Review individual failures because total accuracy can hide a lost field. Expand the examples with unseen invoice formats before selecting a prompt.

## Run locally

Use Python 3.12 in a virtual environment. The default run uses the included synthetic fixture.

```sh
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
```

Copy [sample.json](sample.json) to `private-input.json`, edit the values and run `python main.py private-input.json`. Keep sensitive records out of version control.

## Local inference

With Ollama running and a model installed, run `python main.py sample.json --model llama3.1:8b`. This sends input to the local Ollama endpoint. Review generated content before use. The default run and CI need no model.

## Example result

~~~json
{
  "fields": 4,
  "accuracy": {
    "baseline": 0.75,
    "candidate": 0.75
  },
  "failures": [
    {
      "case": 0,
      "field": "due",
      "regression": false,
      "outputs": {
        "baseline": {
          "id": "INV-72",
          "due": "920.00"
        },
        "candidate": {
          "id": "INV-72",
          "due": "720.00"
        }
      }
    },
    {
      "case": 1,
      "field": "id",
      "regression": true,
      "outputs": {
        "baseline": {
          "id": "A18",
          "due": "0.00"
        },
        "candidate": {
          "id": "18",
          "due": "0.00"
        }
      }
    }
  ]
}
~~~

See [one local Llama 3.1 8B run](model-example.json) on the same synthetic input. Generated keys and values can vary. This small example demonstrates behavior and cannot establish general accuracy.
