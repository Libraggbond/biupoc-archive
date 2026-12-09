---
title: 'blockchain-rpc-txpool-exposed: Blockchain RPC - txpool_content Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Blockchain RPC
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/blockchain-rpc-txpool-exposed.yaml
biupoc_url: https://poc.biu.life/ti/WaKwcTTY_7qpai_9XK0PXC773bw0pEMdvlvrYPQwgCmtfZ3lsYRaN0M5T2w8TGZ5hJ7yPjWax2jrtzUhqbNRtqZq-lk_EC_YNlesvIA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/blockchain-rpc-txpool-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/blockchain-rpc-txpool-content-exposed_29132
- https://s4e.io/tools/blockchain-rpc-txpool_content-exposed-5783
- https://cve.imfht.com/poc_detail/c14fc60de6cf4a4e7e02d65bccedd996e45aa0e6
- https://www.quicknode.com/docs/ethereum/txpool_content
- https://geth.ethereum.org/docs/interacting-with-geth/rpc/ns-txpool
---

# blockchain-rpc-txpool-exposed: Blockchain RPC - txpool_content Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WaKwcTTY_7qpai_9XK0PXC773bw0pEMdvlvrYPQwgCmtfZ3lsYRaN0M5T2w8TGZ5hJ7yPjWax2jrtzUhqbNRtqZq-lk_EC_YNlesvIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Blockchain RPC
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

The blockchain RPC endpoint exposes the txpool_content method, which returns all pending (unmined) transactions in the mempool including sender addresses, transaction data, gas prices, and values. This enables frontrunning attacks, sandwich attacks, and other MEV (Maximal Extractable Value) exploitation against users.

## PoC

```yaml
id: blockchain-rpc-txpool-exposed

info:
  name: Blockchain RPC - txpool_content Exposed
  author: 0xBassia
  severity: high
  description: |
    The blockchain RPC endpoint exposes the txpool_content method, which returns all pending (unmined) transactions in the mempool including sender addresses, transaction data, gas prices, and values. This enables frontrunning attacks, sandwich attacks, and other MEV (Maximal Extractable Value) exploitation against users.
  impact: |
    An attacker can monitor pending transactions in real-time to perform frontrunning (executing trades before victims), sandwich attacks (placing buy/sell orders around a victim's swap), and general mempool surveillance. This directly impacts every user performing DeFi transactions on the chain.
  remediation: |
    Disable txpool_content, txpool_status, and txpool_inspect on public RPC endpoints. These should only be accessible to internal validator/sequencer nodes. If needed for tooling, expose them on a separate authenticated endpoint.
  reference:
    - https://geth.ethereum.org/docs/interacting-with-geth/rpc/ns-txpool
    - https://ethereum.org/en/developers/docs/mev/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: "jsonrpc"
  tags: misconfig,blockchain,rpc,txpool,mev,web3

http:
  - raw:
      - |
        POST / HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json

        {"jsonrpc":"2.0","method":"txpool_content","params":[],"id":1}

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"jsonrpc"'
          - '"result"'
          - '"pending"'
          - '"queued"'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205843c301e4760f6e5304ac63171b5959e2631b123af52a868574ed8e697b4b470221008aec93db1b2dbbd979be8b3f84f17a79167152a6fca1f0ed0846300adf5b9e6f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_blockchain-rpc-txpool-exposed-blockchain-rpc-txpool-content-exposed.yaml`](../../pocs/2026/2026_blockchain-rpc-txpool-exposed-blockchain-rpc-txpool-content-exposed.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/blockchain-rpc-txpool-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/blockchain-rpc-txpool-content-exposed_29132
- https://s4e.io/tools/blockchain-rpc-txpool_content-exposed-5783
- https://cve.imfht.com/poc_detail/c14fc60de6cf4a4e7e02d65bccedd996e45aa0e6
- https://www.quicknode.com/docs/ethereum/txpool_content
- https://geth.ethereum.org/docs/interacting-with-geth/rpc/ns-txpool
