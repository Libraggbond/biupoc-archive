---
title: 'ssh-weakkey-exchange-algo: SSH Weak Key Exchange Algorithms Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ssh
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-weakkey-exchange-algo.yaml
biupoc_url: https://poc.biu.life/ti/TvbAhs62z8zXij7MjcKnmUqXbs60U8-DwNtEaNihVkJX_Z78ILEfczk-yFrjryuCTH3LEw3Zh3RwKdMSz1nF_irg98zde3W2Tpbod03lxeamQpg
references:
- https://www.tenable.com/plugins/nessus/153953
- https://www.virtuesecurity.com/kb/ssh-weak-key-exchange-algorithms-enabled/
- https://community.cisco.com/t5/network-security/ssh-weak-key-exchange-algorithms-enabled-has-been-raised-on-va/td-p/4558527
- https://www.rapid7.com/db/vulnerabilities/ssh-weak-kex-algorithms/
- https://www.moxa.com/en/support/product-support/security-advisory/mpsa-257313-security-enhancement-ssh-weak-key-exchange-algorithms-enabled
- https://knowledge.broadcom.com/external/article/296868/how-to-remove-weak-ssh-key-exchange-algo.html
- https://help.defense.com/en/articles/7947052-ssh-weak-key-exchange-algorithms-enabled-linux-vulnerability
- https://access.redhat.com/solutions/4278651
- https://www.dell.com/support/kbdoc/en-us/000195307/powerscale-ssh-key-exchange-algorithm-is-flagged-by-security-vulnerability-scanners-diffie-hellman-group1-sha1
- https://forum.cloudron.io/topic/10084/disable-ssh-weak-key-exchange-algorithms
---

# ssh-weakkey-exchange-algo: SSH Weak Key Exchange Algorithms Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TvbAhs62z8zXij7MjcKnmUqXbs60U8-DwNtEaNihVkJX_Z78ILEfczk-yFrjryuCTH3LEw3Zh3RwKdMSz1nF_irg98zde3W2Tpbod03lxeamQpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ssh
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SSH Weak Key Exchange Algorithms Enabled indicates that the SSH server or client is configured to allow the use of less secure key exchange methods, posing a potential security risk during the establishment of secure connections. It's crucial to update configurations to prioritize stronger key exchange algorithms.

## PoC

```yaml
id: ssh-weakkey-exchange-algo

info:
  name: SSH Weak Key Exchange Algorithms Enabled
  author: pussycat0x
  severity: low
  description: |
    SSH Weak Key Exchange Algorithms Enabled indicates that the SSH server or client is configured to allow the use of less secure key exchange methods, posing a potential security risk during the establishment of secure connections. It's crucial to update configurations to prioritize stronger key exchange algorithms.
  reference:
    - https://www.tenable.com/plugins/nessus/153953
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
          - "ServerKex"

      - type: word
        words:
          - "diffie-hellman-group-exchange-sha1"
          - "diffie-hellman-group1-sha1"
          - "gss-gex-sha1"
          - "gss-group1-sha1"
          - "gss-group14-sha1"
          - "rsa1024-sha1"
        condition: or
# digest: 4b0a00483046022100bb3ec953d01b159e56bdde2565a3f7b745c3df475b2da33db4eb0ca2ea39affa022100b3a2194f54f27651c8e443d3af75c57c1d3cde6f62c7eee4f9275ac2c5444fa1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-weakkey-exchange-algo-ssh-weak-key-exchange-algorithms-enabled.yaml`](../../pocs/2025/2025_ssh-weakkey-exchange-algo-ssh-weak-key-exchange-algorithms-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-weakkey-exchange-algo.yaml
- https://www.tenable.com/plugins/nessus/153953
- https://www.virtuesecurity.com/kb/ssh-weak-key-exchange-algorithms-enabled/
- https://community.cisco.com/t5/network-security/ssh-weak-key-exchange-algorithms-enabled-has-been-raised-on-va/td-p/4558527
- https://www.rapid7.com/db/vulnerabilities/ssh-weak-kex-algorithms/
- https://www.moxa.com/en/support/product-support/security-advisory/mpsa-257313-security-enhancement-ssh-weak-key-exchange-algorithms-enabled
- https://knowledge.broadcom.com/external/article/296868/how-to-remove-weak-ssh-key-exchange-algo.html
- https://help.defense.com/en/articles/7947052-ssh-weak-key-exchange-algorithms-enabled-linux-vulnerability
- https://access.redhat.com/solutions/4278651
- https://www.dell.com/support/kbdoc/en-us/000195307/powerscale-ssh-key-exchange-algorithm-is-flagged-by-security-vulnerability-scanners-diffie-hellman-group1-sha1
- https://forum.cloudron.io/topic/10084/disable-ssh-weak-key-exchange-algorithms
