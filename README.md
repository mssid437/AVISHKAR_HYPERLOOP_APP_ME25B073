# Avishkar Hyperloop Control Centre

This project is a Streamlit-based operations dashboard for a small Hyperloop pod simulation. It combines role-aware access controls, API-backed telemetry panels, and a neon UI shell while keeping runtime behavior deterministic enough for debugging. The code is intentionally stateful (via `st.session_state`) so user actions, simulated pod wear, and audit records survive Streamlit reruns.

## System Overview

The app is organized as a layered flow:

1. Runtime setup and master UI style injection.
2. Session-state initialization and access-control primitives.
3. API and data helper functions (weather, facts, energy knowledge).
4. Auth boundary (`render_login()` + `st.stop()` for unauthenticated users).
5. Sidebar command surface (status, emergency stop, export, logout).
6. Main operational modules (overview, tracker, route monitoring, comparison, additional features).

The design choice here is practical: keep helper logic near the top, then render the app top-to-bottom once state is ready.

## Core Architecture Layers

### 1) Presentation Layer
- Centralized CSS injection through `inject_master_css()` keeps style drift under control.
- UI sections are rendered in a fixed order to avoid jumpy layout behavior across reruns.
- Section wrappers and metrics are intentionally repetitive: they keep the operator view predictable.

### 2) Interaction Layer
- Sidebar hosts high-impact controls (emergency stop, export auth, logout).
- Main area is read-heavy and comparison-heavy; write actions are minimized.
- Feature tab switches trigger `st.rerun()` explicitly to avoid double-click tab lag.

### 3) Domain Logic Layer
- Pod telemetry is simulated with wear + battery coupling in `_simulate_wear_and_update_pods()`.
- Maintenance risk combines status flags and predictive thresholds.
- Weather-driven speed recommendations are computed from normalized weather payloads.

### 4) Audit & Export Layer
- `_append_session_log()` records action events with timestamp and context.
- Emergency stop captures before/after snapshots for every pod.
- `_build_export_dataframe()` enriches logs with requester identity and emergency-stop usage.

## External Integrations

### Weather APIs
- Primary source: OpenWeatherMap (`get_weather()` with API key from Streamlit secrets or environment).
- Fallback source: Open-Meteo when key-based call is unavailable or fails.
- Both calls use request timeouts to avoid blocking the UI thread.

### Normalization Strategy
- `_to_openweather_shape_from_open_meteo()` converts fallback payloads into OpenWeather-like structure.
- Downstream modules read one unified schema (`main`, `weather`, `wind`) regardless of provider.
- This keeps conditional logic in one place instead of leaking provider-specific checks across the app.

### Knowledge Enrichment APIs
- Fun facts and energy tips are sourced from Wikipedia REST summaries.
- Reasoning is simple: no extra dependency stack, stable public endpoint, and relevant technical context.

## Data & State Management

The app leans on two persistence mechanisms:

### 1) `st.session_state`
- Stores auth state, role, pods, wear, feature selection, weather cache metadata, and logs.
- This preserves context across reruns (which Streamlit triggers frequently on widget interaction).
- Export and emergency authorization flags are also session-scoped to keep actions explicit.

### 2) `@st.cache_data`
- `get_live_fact()` uses short TTL caching (300s) to reduce repetitive fact fetches.
- `_fetch_energy_topic_summary()` uses a longer TTL (1800s) since topic summaries are stable.
- `get_energy_tips()` uses intermediate TTL (900s) and hourly seed selection for stable rotation.

### Logging Cap
- Session logs are capped at 200 entries.
- This is a deliberate performance guardrail so the UI does not degrade over long sessions.

## Visualization & Simulation

### Pod Wear Simulation
- Each rerun applies a `random.uniform(0.1, 1.5)` wear increment per pod.
- Battery drop is derived from wear delta (`wear_delta * 0.2`) to preserve causal relation.
- This is not physics-grade modeling; it is operational simulation for dashboard behavior.

### Maintenance Thresholds
- Predictive maintenance is flagged when `wear > 75` or `battery < 25`.
- The thresholds are early-warning biased: they favor intervention over optimistic waiting.

### Track Interpolation Logic
- Pod map uses an approximate loop and interpolates position by progress percentage.
- `interpolate_track_point()` walks segment lengths on a closed polyline for smooth movement.
- This avoids marker teleporting between sparse coordinates and keeps motion coherent.

### Map Rendering Strategy
- Preferred renderer: PyDeck with layered path + points + labels.
- Fallback renderer: `st.map()` when PyDeck is unavailable.
- The fallback exists to keep the map usable in constrained runtimes.

## Security & Access Control

### Authentication
- Login is required before any dashboard content is rendered.
- Current user store is dictionary-based (`USERS`) and session-backed.

### Role Logic
- Access checks use numeric hierarchy (`ROLE_LEVELS`) via `check_access()`.
- This keeps role comparisons straightforward and easy to extend.

### Sensitive Action Authorization
- Export and emergency stop are guarded with dialog-based credential prompts.
- Emergency stop also requires a reason, and both actions are logged with actor identity.
- This is lightweight but effective for an operator dashboard prototype.

## Design Philosophy

1. Keep the UI readable first; effects come second.
2. Centralize complexity (API normalization, auth checks, logging) so rendering stays simple.
3. Prefer graceful degradation over hard failure (API fallback, map fallback, cached defaults).
4. Record enough context for debugging without building a full backend event system.
5. Treat Streamlit reruns as a runtime constraint, not an annoyance.

## Limitations

- User management is currently hardcoded and suitable for prototype use, not production IAM.
- Credentials are plain dictionary values in code; secure secret storage is only partial.
- Session logs are in-memory and reset when session ends (no persistent backend sink).
- Simulation values are heuristic and not calibrated against real pod telemetry.
- Map path is an approximate corridor, not geofenced operational infrastructure.
- Role hierarchy exists, but the current runtime profile is effectively admin-centric.

