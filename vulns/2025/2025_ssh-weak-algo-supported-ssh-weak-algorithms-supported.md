---
title: 'ssh-weak-algo-supported: SSH Weak Algorithms Supported'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ssh
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-weak-algo-supported.yaml
biupoc_url: https://poc.biu.life/ti/IbF7CfyF7r9fJkJRh6IB_1QLp1i3WlFSiI-2eULNVryBUJQle6KYOjO_qfZV2ub-BuKOAFHvoyvNBQMnqS1Bn-B159NO
references:
- https://www.tenable.com/plugins/nessus/90317
- https://success.trendmicro.com/en-US/solution/KA-0008557
- https://www.virtuesecurity.com/kb/ssh-weak-key-exchange-algorithms-enabled/
- https://www.rapid7.com/db/vulnerabilities/ssh-weak-kex-algorithms/
- https://live.paloaltonetworks.com/t5/general-topics/how-to-remove-ssh-weak-algorithms-and-not-impact-ipsec-tunnels/td-p/508043
- https://knowledge.broadcom.com/external/article/296868/how-to-remove-weak-ssh-key-exchange-algo.html
- https://www.tenable.com/plugins/nessus/153953
- https://andre-networking.blogspot.com/2016/05/ssh-weak-algorithms-supported.html
- https://unix.stackexchange.com/questions/333728/how-to-disable-weak-ciphers-in-ssh
- https://support.securityscorecard.com/hc/en-us/articles/115003473046-SSH-Supports-Weak-Cipher
- https://medium.com/@mehmetsungur90/weak-key-exchange-kex-algorithm-s-supported-ssh-ab5bd1b8fcf0
- https://linuxplayer.wordpress.com/2020/01/20/ssh-weak-ciphers-and-mac-algorithms-hardening/
- https://www.moxa.com/en/support/product-support/security-advisory/mpsa-259471-security-enhancement-ssh-weak-algorithms-supported
---

# ssh-weak-algo-supported: SSH Weak Algorithms Supported

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IbF7CfyF7r9fJkJRh6IB_1QLp1i3WlFSiI-2eULNVryBUJQle6KYOjO_qfZV2ub-BuKOAFHvoyvNBQMnqS1Bn-B159NO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ssh
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SSH weak algorithms are outdated cryptographic methods that pose security risks. Identifying and disabling these vulnerable algorithms is crucial for enhancing the overall security of SSH connections.

## PoC

```yaml
id: ssh-weak-algo-supported

info:
  name: SSH Weak Algorithms Supported
  author: pussycat0x
  severity: medium
  description: |
    SSH weak algorithms are outdated cryptographic methods that pose security risks. Identifying and disabling these vulnerable algorithms is crucial for enhancing the overall security of SSH connections.
  reference:
    - https://www.tenable.com/plugins/nessus/90317
  metadata:
    verified: true
    max-request: 2
    shodan-query: product:"OpenSSH"
  tags: js,enum,ssh,misconfig,network,vuln

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      let m = require("nuclei/ssh");
      let c = m.SSHClient();
      let response = c.ConnectSSHInfoMode(Host, Port);
      Export(response);
    args:
      Host: "{{Host}}"
      Port: "22"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "client_to_server_ciphers"
          - "server_to_client_ciphers"
        condition: and

      - type: word
        words:
          - "arcfour"
          - "arcfour128"
          - "arcfour256"
        condition: or
# digest: 4a0a0047304502210092451cd65b8d7c3a656a7a0baa863f9a55783ed6f6a68e09049bb5d8fe7d38e20220224fd04b115c2cf7830607a3c6210f5e95afb9be51a446a016dad28f128800f9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-weak-algo-supported-ssh-weak-algorithms-supported.yaml`](../../pocs/2025/2025_ssh-weak-algo-supported-ssh-weak-algorithms-supported.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-weak-algo-supported.yaml
- https://www.tenable.com/plugins/nessus/90317
- https://success.trendmicro.com/en-US/solution/KA-0008557
- https://www.virtuesecurity.com/kb/ssh-weak-key-exchange-algorithms-enabled/
- https://www.rapid7.com/db/vulnerabilities/ssh-weak-kex-algorithms/
- https://live.paloaltonetworks.com/t5/general-topics/how-to-remove-ssh-weak-algorithms-and-not-impact-ipsec-tunnels/td-p/508043
- https://knowledge.broadcom.com/external/article/296868/how-to-remove-weak-ssh-key-exchange-algo.html
- https://www.tenable.com/plugins/nessus/153953
- https://andre-networking.blogspot.com/2016/05/ssh-weak-algorithms-supported.html
- https://unix.stackexchange.com/questions/333728/how-to-disable-weak-ciphers-in-ssh
- https://support.securityscorecard.com/hc/en-us/articles/115003473046-SSH-Supports-Weak-Cipher
- https://medium.com/@mehmetsungur90/weak-key-exchange-kex-algorithm-s-supported-ssh-ab5bd1b8fcf0
- https://linuxplayer.wordpress.com/2020/01/20/ssh-weak-ciphers-and-mac-algorithms-hardening/
- https://www.moxa.com/en/support/product-support/security-advisory/mpsa-259471-security-enhancement-ssh-weak-algorithms-supported
