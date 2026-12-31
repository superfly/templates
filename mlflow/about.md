Know which experiment gave your best model, and how to make it again. [MLflow™](https://mlflow.org) is a free, open source experiment tracking platform that records every training run, and a popular self-hosted alternative to Weights & Biases. Add a few lines to your code, and it saves the parameters, the metrics, the charts and the model files. A registry keeps the versions you ship, and tracing shows what your LLM apps and agents do. There is no charge for each person, each run or each hour of training.

This template runs an MLflow server on Fly.io with a password, a disk for your runs and an HTTPS address, so notebooks, training jobs and teammates all log to one place.

## What you can do with MLflow

- **Compare runs instead of remembering them.** Sort a hundred experiments by accuracy and see which settings made the difference.
- **Log without extra work.** Automatic logging works with scikit-learn, PyTorch, XGBoost, LightGBM and others after one line of code.
- **Know what is in production.** Register a model, give each version an alias such as "champion", and load it by name.
- **Train anywhere, look in one place.** A notebook on Google Colab, a GPU server and your laptop can all report to the same address.
- **Follow your LLM apps.** Record each prompt, tool call and answer from apps built with OpenAI, Anthropic, LangChain and more.
- **Reproduce old results.** Each run keeps its code version, settings and files, so last spring's model is no mystery.

## MLflow compared with other tools

### MLflow vs Weights & Biases

Weights & Biases, now part of CoreWeave, is a polished hosted service with detailed live charts, reports and hyperparameter sweeps. It is a commercial product, and running it on your own servers takes a license. MLflow is open source from end to end, and any team can host it. Pick Weights & Biases if you want rich reports and nothing to run. Pick MLflow if you want your data on your own server and no price for each seat.

### MLflow vs TensorBoard

TensorBoard draws training curves from log files, and it is a good way to watch one model learn. It doesn't keep a searchable history for a team, and it has no model registry. Many people use both: TensorBoard for the details of one run, and MLflow to compare all of them.

### MLflow vs Arize Phoenix

Phoenix is built for LLM apps and agents: traces, evaluation and prompts. MLflow traces those too, but its home is model training, with experiments and a registry. If you never train a model, look at Phoenix. If you do, MLflow covers both. Fly.io has a template for each.

## Managed MLflow or self-hosting

Databricks, where MLflow began, includes a managed version in its platform, and Amazon SageMaker and Azure Machine Learning offer it as well. Those make sense if your data and training are already there. See [Managed MLflow on Databricks](https://www.databricks.com/product/managed-mlflow).

If they aren't, a small server of your own is simpler: the same open source MLflow, with your runs on your own disk and no platform to adopt. You would normally need a server, storage, HTTPS and a login, because MLflow starts with no password. This template sets up all four.

## Hosting MLflow on Fly.io

The template runs MLflow from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, the model files and the user accounts. MLflow's own sign-in is on from the first start, and the launch creates the admin password for you. The app gets an HTTPS address that works from any notebook or training job, wherever it runs. You choose the region, and there is nothing else to configure.

## Why run MLflow on Fly.io

- **Ready when a job ends at 4 a.m.** The Machine stays on, so a long training run can always save its results.
- **Not open to the world.** Many MLflow servers sit on the internet with no login. This one asks for a password on every request.
- **Your models stay yours.** Runs and model files are on your own Volume, encrypted at rest, with a snapshot every day.
- **Works with any GPU.** Train on the cloud, the cluster or the desktop that has the hardware. MLflow only needs an address to report to.

## After you deploy

1. Save the admin password from the deploy's first step, open the app and sign in as `admin`.
2. Set the tracking address, user name and password in your notebook or training job.
3. Turn on automatic logging and start a run.
4. Create an account for each teammate.

The deploy notes below cover the exact settings, updates, backups and larger models.

## Questions

### Is MLflow free?

Yes. MLflow is open source under the Apache 2.0 license, for commercial use too, with no paid edition of the software itself. Cloud vendors charge for managed versions. On Fly.io you pay for the server and its disk. MLflow is a trademark of LF Projects, LLC.

### How much does it cost to self-host MLflow?

{cost} The software costs nothing, so the cost is one Machine and a Volume, whatever the size of your team. Large model files need a larger Volume.

### What are the alternatives to MLflow?

Weights & Biases or Comet, if you want a hosted service with richer charts. TensorBoard, if you only need the curves of one run. Arize Phoenix, if you build LLM apps and don't train models.

### Do I need Databricks to use MLflow?

No. MLflow runs by itself on any server, and this template has no connection to Databricks. The same code works later if you move to a managed version. You only change the tracking address.

### Can my team share one MLflow server?

Yes. The admin creates an account for each person. By default everyone can read all the experiments, and people control the ones they create.

### Can I use MLflow for LLM apps and agents?

Yes. MLflow records traces from OpenAI, Anthropic, LangChain, LlamaIndex and many other libraries, and you can evaluate answers from your own code. Traces show up next to your experiments.

### Can I move my existing runs to this server?

Point new runs at the new address and they appear at once. For old ones, MLflow has an open source export and import tool that copies experiments and models between servers.

### Is my data safe?

Runs, metrics and models are on your own Volume, encrypted at rest, and every request needs a user name and a password over HTTPS. Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days.

## Deploy MLflow on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the admin account and the HTTPS address. A few minutes later you add three settings to your notebook and watch the first run appear.

## Links

- [MLflow website](https://mlflow.org)
- [MLflow source on GitHub](https://github.com/mlflow/mlflow)
- [MLflow docs](https://mlflow.org/docs/latest/)
- [Managed MLflow on Databricks](https://www.databricks.com/product/managed-mlflow)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
