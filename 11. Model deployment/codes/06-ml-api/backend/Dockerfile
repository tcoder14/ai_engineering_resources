# Start from an image that already has Python installed
FROM python:3.12-slim

# Copy the uv program from its official image
COPY --from=ghcr.io/astral-sh/uv:0.13.6 /uv /bin/uv

WORKDIR /app

# Install dependencies first. Docker caches this step, so changing main.py won't reinstall torch.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen

# Download the model weights now, so the container doesn't download them on every start
RUN uv run python -c "from torchvision.models import resnet18, ResNet18_Weights; resnet18(weights=ResNet18_Weights.DEFAULT)"

COPY main.py ./

EXPOSE 8000
CMD ["uv", "run", "fastapi", "run", "main.py", "--port", "8000"]
