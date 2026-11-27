"""
TrustLoop Latency, Overhead, and Throughput Benchmarking Suite
Measures actual execution times across 2,000 runs per component.
Saves results to benchmark_metrics.json.
"""
import time
import json
import statistics
import numpy as np
from sklearn.ensemble import IsolationForest

def benchmark_pipeline():
    results = {}

    # 1. Isolation Forest Inference Latency
    # Baseline genuine training set (15 samples, 4 features)
    X_train = np.random.normal(loc=[110, 135, 450, 0.25], scale=[10, 15, 30, 0.05], size=(20, 4))
    model = IsolationForest(n_estimators=100, contamination=0.1, random_state=42).fit(X_train)
    sample = np.array([[115.0, 140.0, 440.0, 0.26]])

    # Warmup
    for _ in range(50):
        _ = model.decision_function(sample)

    times_if = []
    for _ in range(2000):
        t0 = time.perf_counter()
        _ = model.decision_function(sample)
        times_if.append((time.perf_counter() - t0) * 1000.0)

    results["isolation_forest_inference"] = {
        "unit": "ms",
        "mean": statistics.mean(times_if),
        "median_p50": statistics.median(times_if),
        "p90": np.percentile(times_if, 90),
        "p99": np.percentile(times_if, 99),
        "throughput_ops_sec": 1000.0 / statistics.median(times_if)
    }

    # 2. Isolation Forest Model Training (Cold-Start Enrollment)
    times_train = []
    for _ in range(200):
        t0 = time.perf_counter()
        _ = IsolationForest(n_estimators=100, contamination=0.1, random_state=42).fit(X_train)
        times_train.append((time.perf_counter() - t0) * 1000.0)

    results["model_training_enrollment"] = {
        "unit": "ms",
        "mean": statistics.mean(times_train),
        "median_p50": statistics.median(times_train),
        "p90": np.percentile(times_train, 90),
        "p99": np.percentile(times_train, 99),
        "throughput_ops_sec": 1000.0 / statistics.median(times_train)
    }

    # 3. Trust Score Exponential Moving Average (EMA) & Drift Update
    times_ema = []
    score = 100.0
    for _ in range(5000):
        t0 = time.perf_counter()
        # Trust update formula: T_t = alpha * T_{t-1} + (1 - alpha) * raw_score - penalty
        raw_score = 88.5
        alpha = 0.85
        penalty = 0.0
        score = alpha * score + (1.0 - alpha) * raw_score - penalty
        if score > 100.0: score = 100.0
        if score < 0.0: score = 0.0
        times_ema.append((time.perf_counter() - t0) * 1000.0)

    results["trust_ema_update"] = {
        "unit": "ms",
        "mean": statistics.mean(times_ema),
        "median_p50": statistics.median(times_ema),
        "p90": np.percentile(times_ema, 90),
        "p99": np.percentile(times_ema, 99),
        "throughput_ops_sec": 1000.0 / (statistics.median(times_ema) if statistics.median(times_ema) > 0 else 0.0001)
    }

    # 4. Haversine Distance & Impossible Travel Calculation
    import math
    def haversine(lat1, lon1, lat2, lon2):
        R = 6371.0
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = (math.sin(dlat / 2) ** 2 +
             math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
             math.sin(dlon / 2) ** 2)
        return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    times_geo = []
    for _ in range(5000):
        t0 = time.perf_counter()
        d = haversine(37.7749, -122.4194, 50.1109, 8.6821)
        speed = d / 0.5 # 30 mins
        is_imp = speed > 900.0
        times_geo.append((time.perf_counter() - t0) * 1000.0)

    results["haversine_impossible_travel"] = {
        "unit": "ms",
        "mean": statistics.mean(times_geo),
        "median_p50": statistics.median(times_geo),
        "p90": np.percentile(times_geo, 90),
        "p99": np.percentile(times_geo, 99),
        "throughput_ops_sec": 1000.0 / (statistics.median(times_geo) if statistics.median(times_geo) > 0 else 0.0001)
    }

    # 5. Full End-to-End Synthetic Ingestion Pipeline (Scale -> Score -> EMA -> State)
    times_pipe = []
    scaler_mean = np.mean(X_train, axis=0)
    scaler_std = np.std(X_train, axis=0) + 1e-6
    for _ in range(2000):
        t0 = time.perf_counter()
        # Normalize
        z = (sample - scaler_mean) / scaler_std
        # Anomaly score
        raw = float(model.decision_function(sample)[0])
        # Map to 0-100
        risk = max(0.0, min(100.0, (0.25 - raw) * 200.0))
        # Update trust
        trust = 0.85 * 95.0 + 0.15 * (100.0 - risk)
        # State determination
        if trust < 50: state = "LOCK"
        elif trust < 75: state = "STEP-UP"
        else: state = "MONITOR"
        times_pipe.append((time.perf_counter() - t0) * 1000.0)

    results["full_biometric_pipeline"] = {
        "unit": "ms",
        "mean": statistics.mean(times_pipe),
        "median_p50": statistics.median(times_pipe),
        "p90": np.percentile(times_pipe, 90),
        "p99": np.percentile(times_pipe, 99),
        "throughput_ops_sec": 1000.0 / statistics.median(times_pipe)
    }

    # Output
    with open("benchmark_metrics.json", "w") as f:
        json.dump(results, f, indent=2)

    print("Benchmarking completed successfully:")
    for k, v in results.items():
        print(f"  - {k}: p50 = {v['median_p50']:.4f} ms | p99 = {v['p99']:.4f} ms | Throughput = {v['throughput_ops_sec']:.1f} ops/sec")

if __name__ == "__main__":
    benchmark_pipeline()
