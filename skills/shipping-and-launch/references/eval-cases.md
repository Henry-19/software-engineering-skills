# Eval Cases — shipping-and-launch

1. **Scenario:** Deploying a new checkout provider.
   - **GREEN:** Uses feature flag + canary 5% rollout + documented rollback (`flag=off`) + 15-minute 5xx/latency watch.
