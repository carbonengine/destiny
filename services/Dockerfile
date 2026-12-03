# syntax=docker/dockerfile:1
ARG NATIVE_IMAGE=destiny-native:local
FROM rust:1.95-trixie AS rust-build
RUN apt-get update && apt-get install -y --no-install-recommends protobuf-compiler && rm -rf /var/lib/apt/lists/*
WORKDIR /work
COPY proto proto
COPY deploy/allocation deploy/allocation
COPY services/Cargo.toml services/Cargo.lock services/build.rs services/
COPY services/src services/src
COPY services/sql services/sql
RUN cargo build --manifest-path services/Cargo.toml --release --locked --bin destiny-server

FROM debian:trixie-slim AS carbon-client
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates cmake g++ libgrpc++-dev libprotobuf-dev ninja-build pkg-config \
    protobuf-compiler protobuf-compiler-grpc python3-dev && rm -rf /var/lib/apt/lists/*
WORKDIR /work
COPY proto proto
COPY services/carbon services/carbon
RUN cmake -S services/carbon -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/client && cmake --build build --parallel 2 && cmake --install build

FROM ${NATIVE_IMAGE}
RUN apt-get update && apt-get install -y --no-install-recommends libgrpc++1.51t64 libprotobuf32t64 \
    && rm -rf /var/lib/apt/lists/*
COPY --from=rust-build /work/services/target/release/destiny-server /usr/local/bin/destiny-server
COPY --from=carbon-client /client/destiny_carbon /opt/destiny-native/python/destiny_carbon
RUN /opt/destiny-native/bin/destiny-native --python -c 'import blue, destiny, destiny_carbon; destiny_carbon.configure_identity("build-probe", "ephemeral"); assert destiny.Ballpark().currentTime == 0'
USER 65532:65532
EXPOSE 50051 8080
ENTRYPOINT ["/usr/local/bin/destiny-server"]
