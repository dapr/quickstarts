# Dapr distributed lock

In this quickstart, you'll run a Python service that uses Dapr's distributed lock API to make sure only one worker at a time processes an order. The service plays two workers, `worker-1` and `worker-2`, that compete for a lock on the same order.

Visit [this](https://docs.dapr.io/developing-applications/building-blocks/distributed-lock/) link for more information about Dapr and the distributed lock API.

> **Note:** This example leverages the Dapr client SDK. The distributed lock API is in alpha, so the SDK prints a warning when you use it.

This quickstart includes one service:

- Python service `order-processor`

It uses the `lockstore` component in [`../../components`](../../components/lockstore.yaml), which stores locks in the Redis instance that `dapr init` starts locally.

### What the service does

1. `worker-1` acquires the lock on `order-100`.
1. `worker-2` tries to acquire the same lock and fails, because `worker-1` holds it.
1. `worker-1` releases the lock.
1. `worker-2` tries again and succeeds.
1. `worker-1` tries to release the lock and is refused, because only the owner can release a lock.
1. `worker-2` releases the lock.

Each lock also has an expiry. If its owner crashes without releasing it, the lock is released automatically after `EXPIRY_IN_SECONDS`.

### Run Python service with Dapr

1. Install the dependencies:

<!-- STEP
name: Install python dependencies
-->

```bash
uv sync
```

<!-- END_STEP -->

2. Open a new terminal window, navigate to the `order-processor` directory and run the service with Dapr:

<!-- STEP
name: Run order-processor service
expected_stdout_lines:
  - "worker-1 acquired the lock: True"
  - "worker-2 acquired the lock while worker-1 holds it: False"
  - "worker-1 released the lock"
  - "worker-2 acquired the lock: True"
  - "worker-1 unlock result: lock_belongs_to_others"
  - "worker-2 unlock result: success"
  - "Exited App successfully"
expected_stderr_lines:
output_match_mode: substring
background: true
sleep: 15
-->

```bash
cd ./order-processor
dapr run --app-id order-processor --resources-path ../../../components/ -- uv run python app.py
```

<!-- END_STEP -->

```bash
dapr stop --app-id order-processor
```
