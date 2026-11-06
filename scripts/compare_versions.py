from mlflow import MlflowClient

MODEL_NAME = "klasyfikator-nowotworu"

client = MlflowClient(tracking_uri="http://127.0.0.1:5000")

results = []
for version in ["1", "2"]:
    model_version = client.get_model_version(MODEL_NAME, version)
    run = client.get_run(model_version.run_id)
    metrics = run.data.metrics
    results.append((version, run.info.run_name, metrics["accuracy"], metrics["f1_macro"]))

print(f"{'Wersja':<8}{'Run':<16}{'accuracy':>10}{'f1_macro':>10}")
for version, run_name, accuracy, f1 in results:
    print(f"{version:<8}{run_name:<16}{accuracy:>10.4f}{f1:>10.4f}")

best = max(results, key=lambda r: r[3])
client.set_registered_model_alias(MODEL_NAME, "champion", best[0])
print(f"\nAlias champion -> wersja {best[0]} (f1_macro {best[3]:.4f})")
