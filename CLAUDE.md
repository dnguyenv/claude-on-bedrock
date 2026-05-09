# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Jupyter notebook development environment for calling Claude models via AWS Bedrock using the Anthropic Python SDK with Bedrock transport (`AnthropicBedrock`).

## Setup

```bash
source .venv/bin/activate
```

The venv was created with `uv venv --python 3.12`. To reinstall dependencies:

```bash
uv pip install boto3 'anthropic[bedrock]' jupyterlab ipykernel
```

## Running Notebooks

```bash
source .venv/bin/activate
jupyter lab
```

Kernel name: `claude-on-bedrock`

## AWS Authentication

Uses default AWS credential chain (env vars, `~/.aws/credentials`, SSO, instance profile). Set `AWS_REGION` to override the default region (`us-east-1`).

## Bedrock Model IDs

Cross-region inference IDs (prefix `us.`):
- `us.anthropic.claude-opus-4-6-v1`
- `us.anthropic.claude-sonnet-4-6-v1`
- `us.anthropic.claude-haiku-4-5-v1`
