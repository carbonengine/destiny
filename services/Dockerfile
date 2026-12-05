# syntax=docker/dockerfile:1
ARG NATIVE_IMAGE=destiny-native:local
FROM cachyos/cachyos:latest AS rust-build
RUN pacman -Syu --needed --noconfirm ca-certificates base-devel protobuf rustup \
    && rustup toolchain install 1.95.0 --profile minimal \
    && rustup default 1.95.0 \
    && rm -rf /var/cache/pacman/pkg/* /var/lib/pacman/sync/*
WORKDIR /work
COPY proto proto
COPY deploy/allocation deploy/allocation
COPY services/Cargo.toml services/Cargo.lock services/build.rs services/
COPY services/src services/src
COPY services/sql services/sql
RUN cargo build --manifest-path services/Cargo.toml --release --locked --bin destiny-server

FROM cachyos/cachyos:latest AS carbon-client
RUN pacman -Syu --needed --noconfirm ca-certificates base-devel cmake grpc ninja pkgconf protobuf python \
    && rm -rf /var/cache/pacman/pkg/* /var/lib/pacman/sync/*
WORKDIR /work
COPY proto proto
COPY services/carbon services/carbon
RUN cmake -S services/carbon -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/client && cmake --build build --parallel 2 && cmake --install build

# Inherits the headless CachyOS native image.
FROM ${NATIVE_IMAGE} AS service-runtime
RUN pacman -Syu --needed --noconfirm grpc protobuf \
    && rm -rf /var/cache/pacman/pkg/* /var/lib/pacman/sync/*
COPY --from=rust-build /work/services/target/release/destiny-server /usr/local/bin/destiny-server
COPY --from=carbon-client /client/destiny_carbon /opt/destiny-native/python/destiny_carbon
RUN /opt/destiny-native/bin/destiny-native --python -c 'import blue, destiny, destiny_carbon; destiny_carbon.configure_identity("build-probe", "ephemeral"); assert destiny.Ballpark().currentTime == 0'
USER 65532:65532
EXPOSE 50051 8080
ENTRYPOINT ["/usr/local/bin/destiny-server"]
