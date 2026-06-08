ARG UV
ARG PYTHON

FROM ghcr.io/astral-sh/uv:${UV} AS uv

# First, bundle the dependencies into the task root.
FROM public.ecr.aws/lambda/python:${PYTHON} AS builder
ARG WORKSPACE

# Enable bytecode compilation, to improve cold-start performance.
ENV UV_COMPILE_BYTECODE=1

# Disable installer metadata, to create a deterministic layer.
ENV UV_NO_INSTALLER_METADATA=1

# Enable copy mode to support bind mount caching.
ENV UV_LINK_MODE=copy

COPY pyproject.toml pyproject.toml
COPY uv.lock uv.lock

# Bundle the dependencies into the Lambda task root via `uv pip install --target`.
#
# Omit any local packages (`--no-emit-workspace`) and development dependencies (`--no-dev`).
# This ensures that the Docker layer cache is only invalidated when the `pyproject.toml` or `uv.lock`
# files change, but remains robust to changes in the application code.
RUN --mount=from=uv,source=/uv,target=/bin/uv \
    --mount=type=cache,target=/root/.cache/uv \
    uv export --package "${WORKSPACE}" --frozen --no-emit-workspace --no-dev --no-editable  --output-file requirements.txt && \
    uv pip install --requirements requirements.txt --python-platform $(arch)-manylinux2014 --target /dependencies

# Copy local source into the build container.
# This ensures the build cache is invalidated if the local project code changes
COPY src src

# Create build a Package to be installed in the final image.
# Use the main pyproject.toml, uv.lock and src directory (copied above).
# The installed 'wheel' will include both the source code, and precompiled binary.
RUN --mount=from=uv,source=/uv,target=/bin/uv \
    --mount=type=cache,target=/root/.cache/uv \
    uv build --package "${WORKSPACE}" --wheel && \
    uv pip install --no-deps --python-platform $(arch)-manylinux2014 --target /app dist/*.whl

FROM public.ecr.aws/lambda/python:${PYTHON}

# Copy the runtime dependencies from the builder stage.
COPY --from=builder /dependencies ${LAMBDA_TASK_ROOT}
COPY --from=builder /app ${LAMBDA_TASK_ROOT}
