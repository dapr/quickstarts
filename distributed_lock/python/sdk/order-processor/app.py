from dapr.clients import DaprClient

LOCK_STORE = 'lockstore'
# The resource the lock protects. Every worker that wants to process this order
# asks for a lock on the same resource ID.
RESOURCE_ID = 'order-100'
# The lock is released automatically after this many seconds, even if its owner crashes.
EXPIRY_IN_SECONDS = 10

with DaprClient() as client:
    # worker-1 acquires the lock. Using `with` releases it at the end of the block.
    with client.try_lock(LOCK_STORE, RESOURCE_ID, 'worker-1', EXPIRY_IN_SECONDS) as lock:
        print(f'worker-1 acquired the lock: {lock.success}')

        # While worker-1 holds the lock, worker-2 cannot acquire it.
        attempt = client.try_lock(LOCK_STORE, RESOURCE_ID, 'worker-2', EXPIRY_IN_SECONDS)
        print(f'worker-2 acquired the lock while worker-1 holds it: {attempt.success}')

    print('worker-1 released the lock')

    # Now that the lock is free, worker-2 can acquire it.
    attempt = client.try_lock(LOCK_STORE, RESOURCE_ID, 'worker-2', EXPIRY_IN_SECONDS)
    print(f'worker-2 acquired the lock: {attempt.success}')

    # Only the owner can release a lock. worker-1 no longer owns it.
    result = client.unlock(LOCK_STORE, RESOURCE_ID, 'worker-1')
    print(f'worker-1 unlock result: {result.status.name}')

    result = client.unlock(LOCK_STORE, RESOURCE_ID, 'worker-2')
    print(f'worker-2 unlock result: {result.status.name}')
