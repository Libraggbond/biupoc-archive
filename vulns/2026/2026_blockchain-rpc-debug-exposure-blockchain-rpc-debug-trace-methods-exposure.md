---
title: 'blockchain-rpc-debug-exposure: Blockchain RPC Debug Trace Methods - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: blockchain rpc debug exposure
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/blockchain-rpc-debug-exposure.yaml
biupoc_url: https://poc.biu.life/ti/y9mNky9ghr7-FBl8FRKfTr46uAT8-D055p-fQbWhd_CW-fO29Ajd6c0sUVHaQm6tc8OaD2Bbol0goLzKNDwfwiLu48bVXcAcLAm-F0Gv6MbMkGKYTQ
references:
- https://s4e.io/tools/blockchain-rpc-debug-trace-methods-exposure-2602
- https://cve.imfht.com/poc_detail/c9a25b7802ace86f8969e1336b66d271f6ced2ad
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/blockchain-rpc-debug-exposure.yaml
---

# blockchain-rpc-debug-exposure: Blockchain RPC Debug Trace Methods - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y9mNky9ghr7-FBl8FRKfTr46uAT8-D055p-fQbWhd_CW-fO29Ajd6c0sUVHaQm6tc8OaD2Bbol0goLzKNDwfwiLu48bVXcAcLAm-F0Gv6MbMkGKYTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：blockchain rpc debug exposure
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

The blockchain RPC endpoint has debug-level tracing methods enabled (debug_traceTransaction, debug_traceBlockByNumber, trace_block, trace_filter). These methods return complete EVM execution traces including opcodes, stack values, and memory contents, enabling smart contract reverse engineering and targeted attacks.

## PoC

```yaml
id: blockchain-rpc-debug-exposure

info:
  name: Blockchain RPC Debug Trace Methods - Exposure
  author: 0xBassia
  severity: medium
  description: |
    The blockchain RPC endpoint has debug-level tracing methods enabled (debug_traceTransaction, debug_traceBlockByNumber, trace_block, trace_filter). These methods return complete EVM execution traces including opcodes, stack values, and memory contents, enabling smart contract reverse engineering and targeted attacks.
  impact: |
    An attacker can reconstruct the logic of unverified smart contracts, analyze internal call flows, and simulate transactions. Combined with txpool access, this enables sophisticated MEV strategies. Heavy trace calls can also cause resource exhaustion on the RPC node.
  remediation: |
    Disable all debug_* and trace_* namespace methods on public RPC endpoints. If needed for developer tooling, expose them on a separate rate-limited endpoint requiring API key authentication.
  reference:
    - https://geth.ethereum.org/docs/developers/dapp-developer/native
    - https://github.com/ledgerwatch/erigon
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:L
    cvss-score: 6.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: "jsonrpc"
  tags: misconfig,blockchain,rpc,debug,trace,web3

http:
  - raw:
      - |
        POST / HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json

        {"jsonrpc":"2.0","method":"debug_traceTransaction","params":[],"id":1}

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"jsonrpc"'
          - '"error"'
          - "missing value for required argument"
        condition: and

      - type: word
        part: body
        words:
          - "does not exist"
          - "not available"
          - "not found"
          - "not supported"
        negative: true

      - type: status
        status:
          - 200
# digest: 4b0a0048304602210088f0a2af8d5201bbf96337f6e2b7f6e3ac5f0643bba66b00467eadd2a31f18720221009e8055c49c838f2d567789dc4d3cc6c0124b720e3c121dcc7731bf3429dd4ea2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_blockchain-rpc-debug-exposure-blockchain-rpc-debug-trace-methods-exposure.yaml`](../../pocs/2026/2026_blockchain-rpc-debug-exposure-blockchain-rpc-debug-trace-methods-exposure.yaml)


## 参考链接

- https://s4e.io/tools/blockchain-rpc-debug-trace-methods-exposure-2602
- https://cve.imfht.com/poc_detail/c9a25b7802ace86f8969e1336b66d271f6ced2ad
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/blockchain-rpc-debug-exposure.yaml
