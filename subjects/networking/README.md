# Networking

## Learning goal

Understand how computers communicate and use basic tools to inspect name resolution, addresses, routes, and connectivity.

## Suggested progression

1. What a network is.
2. Clients, servers, and network services.
3. IP addresses and ports.
4. IPv4 basics and private address ranges.
5. DNS and name resolution.
6. TCP and UDP at a conceptual level.
7. HTTP and HTTPS.
8. Routing and default gateways.
9. Latency and packet loss.
10. Basic troubleshooting.

## Day lessons

- [Lesson 01 — Interfaces, Routes and Neighbours](lessons/01-interfaces-routes-and-neighbours.md) — Day 28

The matching task lab is in the [Networking labs index](../../labs/networking/README.md). Day 28 uses read-only `ip addr`, `ip route` and `ip neigh` inspection; ping and tracepath are optional.

## Useful inspection tools

```bash
ip address
ip route
ping -c 4 example.com
getent hosts example.com
curl -I https://example.com
ss -tuln
```

Some commands may be restricted by network policy or local environment. Use only systems and services you are authorised to inspect.

## Troubleshooting sequence

1. Confirm the local interface and address.
2. Check the default route.
3. Check whether the hostname resolves.
4. Test connectivity to an approved destination.
5. Check whether the service responds.
6. Record the evidence before changing configuration.

## Evidence

Record the question, commands used, observations, and what each result does and does not prove.
