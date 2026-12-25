FROM public.ecr.aws/docker/library/python:3.13-slim
WORKDIR /app
COPY server.py .
# server.py refuses to start without this, so it can't run on your laptop by accident
ENV INSIDE_MICROVM=1
EXPOSE 8080
CMD ["python3", "server.py"]
