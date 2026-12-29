# Vikas Pritam (coldpacket)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="handshake-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="handshake-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="handshake-wide-dark.svg">
  <img src="handshake-wide-light.svg" alt="An animated TCP conversation. You connect to coldpacket and ask who's this. Vikas Pritam, backend, mostly Go. Built anything? unbotch, drift, purrl, Touchy Bandit. What now? A Redis server that only knows PING. You send PING, it answers PONG, and the connection stays open.">
</picture>

Third-year CS student in Chennai. I build backend services and developer tools, and I learn systems by building small, worse versions of them.

### Payload

- **[unbotch](https://pritam-ago.github.io/unbotch/)** runs the project you just cloned. When it falls over, unbotch looks for the cause on your machine, offers a fix and runs it again. Plain rules, no LLM. Go. ([source](https://github.com/pritam-ago/unbotch))
- **[drift](https://github.com/pritam-ago/driftjs)** is an undo button for your dev Postgres. Snapshot it, see which rows changed, put them back. TypeScript.
- **[Touchy Bandit](https://touchybandit.xyz)** lets you talk to a stranger, one on one. Go and WebSockets on a VM I look after myself.
- **[purrl](https://github.com/pritam-ago/purrl)** finds the file you describe but can't name, using local models. Rust.

<details>
<summary><b>Watch unbotch start a project with no .env and nothing installed</b></summary>
<br>
<img src="https://raw.githubusercontent.com/pritam-ago/unbotch/main/docs/demo.gif" width="560" alt="unbotch up on a project with no .env: it offers to create one, installs both parts, starts the server, then the client">
</details>

### In flight

```console
$ redis-cli
127.0.0.1:6379> PING
PONG
127.0.0.1:6379> SET patience 100
(error) not yet, still teaching it to read
```

A Redis-compatible server in Go, from the socket up. `PING` works. Everything else is next, then Raft.

### Keep the connection open

[vikaspritam.dev](https://www.vikaspritam.dev) · [X](https://x.com/coldpacket) · [DEV.to](https://dev.to/coldpacket) · [LinkedIn](https://www.linkedin.com/in/vikas-pritam/) · [email](mailto:pritamsocrates@gmail.com)

Latest post: [I got tired of setup errors, so I built a tool that fixes them without AI](https://dev.to/coldpacket/i-got-tired-of-setup-errors-so-i-built-a-tool-that-fixes-them-without-ai-54jk)

I'm looking for a backend or infrastructure internship for summer 2027. Send a `SYN`.
