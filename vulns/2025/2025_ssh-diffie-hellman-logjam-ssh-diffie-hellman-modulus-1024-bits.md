---
title: 'ssh-diffie-hellman-logjam: SSH Diffie-Hellman Modulus <= 1024 Bits'
cve: ''
severity: 低危
type: ''
vendor: ''
product: SSH Diffie-Hellman
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/enumeration/ssh/ssh-diffie-hellman-logjam.yaml
biupoc_url: https://poc.biu.life/ti/Klmi6eMarqyCCntzPgU-HW5LRpg1WppF4O8xCRvyx7p9pGuJTlmq5X6kTXrVauST4MaQ3fTxLjtlyoTrgrvtEwFxEKAXOVe2sX9tPjFW3Smw
references:
- https://www.tenable.com/plugins/nessus/86328
- https://support.a10networks.com/support/security_advisory/ssh-dh-modulus-1024-bits-logjam/
- https://weakdh.org/
- https://en.wikipedia.org/wiki/Logjam_(computer_security)
- https://weakdh.org/sysadmin.html
- https://access.redhat.com/articles/1456263
- https://blog.cloudflare.com/logjam-the-latest-tls-vulnerability-explained/
- https://support.cpanel.net/hc/en-us/community/posts/19136370089367-SSH-Diffie-Hellman-Modulus-1024-Bits-Logjam
- https://www.acunetix.com/vulnerabilities/web/tls-ssl-logjam-attack/
- https://datatracker.ietf.org/doc/html/rfc8270
---

# ssh-diffie-hellman-logjam: SSH Diffie-Hellman Modulus <= 1024 Bits

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Klmi6eMarqyCCntzPgU-HW5LRpg1WppF4O8xCRvyx7p9pGuJTlmq5X6kTXrVauST4MaQ3fTxLjtlyoTrgrvtEwFxEKAXOVe2sX9tPjFW3Smw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SSH Diffie-Hellman
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SSH weak algorithms are outdated cryptographic methods that pose security risks. Identifying and disabling these vulnerable algorithms is crucial for enhancing the overall security of SSH connections.

## PoC

```yaml
id: ssh-diffie-hellman-logjam

info:
  name: SSH Diffie-Hellman Modulus <= 1024 Bits
  author: pussycat0x
  severity: low
  description: |
    SSH weak algorithms are outdated cryptographic methods that pose security risks. Identifying and disabling these vulnerable algorithms is crucial for enhancing the overall security of SSH connections.
  reference:
    - https://access.redhat.com/solutions/4278651
  metadata:
    verified: true
    max-request: 2
    shodan-query: product:"OpenSSH"
  tags: js,enum,ssh,misconfig,network,discovery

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
          - "kex_algorithms"

      - type: word
        words:
          - "diffie-hellman-group1-sha1"
# digest: 4a0a004730450221008c2b3ad82250708df0d62a7258c96d484018bfc5493b1a52bd927292b45681120220617fe8d66ee1496c9b69f960cf439195fb6ad2c9d1b6ece288724fd08ec9e69a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-diffie-hellman-logjam-ssh-diffie-hellman-modulus-1024-bits.yaml`](../../pocs/2025/2025_ssh-diffie-hellman-logjam-ssh-diffie-hellman-modulus-1024-bits.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/enumeration/ssh/ssh-diffie-hellman-logjam.yaml
- https://www.tenable.com/plugins/nessus/86328
- https://support.a10networks.com/support/security_advisory/ssh-dh-modulus-1024-bits-logjam/
- https://weakdh.org/
- https://en.wikipedia.org/wiki/Logjam_(computer_security)
- https://weakdh.org/sysadmin.html
- https://access.redhat.com/articles/1456263
- https://blog.cloudflare.com/logjam-the-latest-tls-vulnerability-explained/
- https://support.cpanel.net/hc/en-us/community/posts/19136370089367-SSH-Diffie-Hellman-Modulus-1024-Bits-Logjam
- https://www.acunetix.com/vulnerabilities/web/tls-ssl-logjam-attack/
- https://datatracker.ietf.org/doc/html/rfc8270
