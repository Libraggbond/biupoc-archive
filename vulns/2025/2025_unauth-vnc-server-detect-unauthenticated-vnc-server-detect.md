---
title: 'unauth-vnc-server-detect: Unauthenticated VNC Server - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: VNC Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/unauth-vnc-server-detect.yaml
biupoc_url: https://poc.biu.life/ti/RozG2rnsWxz0hPBeKWy4oJGJQgmuAwQ1pOFh9J_mqDICTx0HNU7BRkSv_0cjz8k-G930FAVhyfWQTRgjFlFb78fLw4A-wdp909NmYgA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/unauth-vnc-server-detect.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
- https://cve.imfht.com/poc_detail/51f8d2fbc6030413262e38d911a2d0483b6caaf1
- https://www.tenable.com/plugins/nessus/26925
- https://www.fortra.com/resources/vulnerabilities/vnc-server-authentication-less
- https://medium.com/@slyd0g/scanning-the-entire-internet-unauthenticated-vnc-servers-f4780279d6b1
- https://www.rapid7.com/db/modules/auxiliary/scanner/vnc/vnc_none_auth/
- https://www.offsec.com/metasploit-unleashed/vnc-authentication/
---

# unauth-vnc-server-detect: Unauthenticated VNC Server - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RozG2rnsWxz0hPBeKWy4oJGJQgmuAwQ1pOFh9J_mqDICTx0HNU7BRkSv_0cjz8k-G930FAVhyfWQTRgjFlFb78fLw4A-wdp909NmYgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：VNC Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The remote host had a VNC server that permitted access without requiring authentication.

## PoC

```yaml
id: unauth-vnc-server-detect

info:
  name: Unauthenticated VNC  Server - Detect
  author: pussycat0x
  severity: critical
  description: |
    The remote host had a VNC server that permitted access without requiring authentication.
  metadata:
    verified: true
    shodan-query: product:"vnc"
  tags: js,network,vnc,unauth,misconfig,vuln

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      var vnc = require('nuclei/vnc');
      var client = new vnc.VNCClient();
      var resp = client.Connect(Host, Port, " ");
      resp;

    args:
      Host: "{{Host}}"
      Port: 5900

    matchers:
      - type: dsl
        dsl:
          - "success == true"
          - "response == true"
        condition: and
# digest: 4b0a00483046022100fbfa7db92ec5cdb00b95f197475f035ee99025128088408d0882b3696dc800fe0221009b02d1586ead773b107cc0bf16562346df46956a7e323ef3d2caa1e5718c63da:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-vnc-server-detect-unauthenticated-vnc-server-detect.yaml`](../../pocs/2025/2025_unauth-vnc-server-detect-unauthenticated-vnc-server-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/unauth-vnc-server-detect.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
- https://cve.imfht.com/poc_detail/51f8d2fbc6030413262e38d911a2d0483b6caaf1
- https://www.tenable.com/plugins/nessus/26925
- https://www.fortra.com/resources/vulnerabilities/vnc-server-authentication-less
- https://medium.com/@slyd0g/scanning-the-entire-internet-unauthenticated-vnc-servers-f4780279d6b1
- https://www.rapid7.com/db/modules/auxiliary/scanner/vnc/vnc_none_auth/
- https://www.offsec.com/metasploit-unleashed/vnc-authentication/
