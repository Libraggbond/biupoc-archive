---
title: 'ssh-cbc-mode-ciphers: SSH Server CBC Mode Ciphers Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ssh
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-cbc-mode-ciphers.yaml
biupoc_url: https://poc.biu.life/ti/3qnHxTRe8NdzN5vVGA9QGeNwO4R_Jnr3TzArFTSBM2bqACb8wdbVQB986GfAQP_9UUfScovONOVkFhTUKv0RgnrPOWmcUn0eZcmP
references:
- https://www.tenable.com/plugins/nessus/70658
- https://success.trendmicro.com/en-US/solution/KA-0008556
- https://community.cisco.com/t5/vpn/ssh-server-cbc-mode-ciphers-enabled-in-cisco-ios-version-15-2-3/td-p/4963452
- https://access.redhat.com/solutions/420283
- https://www.ibm.com/docs/en/guardium-insights/3.x?topic=setup-cbc-ciphers-ssh-vulnerabilities
- https://www.cisco.com/c/en/us/support/docs/security/asa-5500-x-series-firewalls/213283-disable-ssh-server-cbc-mode-ciphers-on-a.html
- https://community.broadcom.com/vmware-cloud-foundation/discussion/ssh-server-cbc-mode-ciphers-enabled
- https://www.dell.com/support/kbdoc/en-us/000205074/powerprotect-dp-series-appliances-and-idpa-security-vulnerability-scanning-detected-ssh-contains-weak-cbc-ciphers-on-acm
- https://thelinuxcluster.com/2022/12/01/how-to-disable-cbc-mode-ciphers-in-rhel-8-or-rocky-linux-8/
---

# ssh-cbc-mode-ciphers: SSH Server CBC Mode Ciphers Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3qnHxTRe8NdzN5vVGA9QGeNwO4R_Jnr3TzArFTSBM2bqACb8wdbVQB986GfAQP_9UUfScovONOVkFhTUKv0RgnrPOWmcUn0eZcmP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ssh
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

"SSH Server CBC Mode Ciphers Enabled" signifies that the SSH server supports Cipher Block Chaining (CBC) mode ciphers, which are known for potential vulnerabilities. This configuration poses a security risk, and it's recommended to disable CBC ciphers in favor of more secure alternatives for enhanced protection during data transmission.

## PoC

```yaml
id: ssh-cbc-mode-ciphers

info:
  name: SSH Server CBC Mode Ciphers Enabled
  author: pussycat0x
  severity: low
  description: |
    "SSH Server CBC Mode Ciphers Enabled" signifies that the SSH server supports Cipher Block Chaining (CBC) mode ciphers, which are known for potential vulnerabilities. This configuration poses a security risk, and it's recommended to disable CBC ciphers in favor of more secure alternatives for enhanced protection during data transmission.
  reference:
    - https://www.tenable.com/plugins/nessus/70658
  metadata:
    verified: true
    max-request: 2
    shodan-query: product:"OpenSSH"
  tags: js,enum,ssh,misconfig,network,vuln

javascript:
  - pre-condition: |
      isPortOpen(Host,Port)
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
          - "aes128-cbc"
          - "aes192-cbc:"
          - "aes256-cbc"
          - "3des-cbc"
          - "blowfish-cbc"
          - "cast128-cbc"
        condition: or
# digest: 4a0a00473045022100a8342def03fd29787107123a3c017eb357073728a7dedc784b94b2a1d5170587022025ebb5270e5fe0b6e5a7881f81b84dd0d2dc5aaed51a385f3c52f104deb0e08b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-cbc-mode-ciphers-ssh-server-cbc-mode-ciphers-enabled.yaml`](../../pocs/2025/2025_ssh-cbc-mode-ciphers-ssh-server-cbc-mode-ciphers-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-cbc-mode-ciphers.yaml
- https://www.tenable.com/plugins/nessus/70658
- https://success.trendmicro.com/en-US/solution/KA-0008556
- https://community.cisco.com/t5/vpn/ssh-server-cbc-mode-ciphers-enabled-in-cisco-ios-version-15-2-3/td-p/4963452
- https://access.redhat.com/solutions/420283
- https://www.ibm.com/docs/en/guardium-insights/3.x?topic=setup-cbc-ciphers-ssh-vulnerabilities
- https://www.cisco.com/c/en/us/support/docs/security/asa-5500-x-series-firewalls/213283-disable-ssh-server-cbc-mode-ciphers-on-a.html
- https://community.broadcom.com/vmware-cloud-foundation/discussion/ssh-server-cbc-mode-ciphers-enabled
- https://www.dell.com/support/kbdoc/en-us/000205074/powerprotect-dp-series-appliances-and-idpa-security-vulnerability-scanning-detected-ssh-contains-weak-cbc-ciphers-on-acm
- https://thelinuxcluster.com/2022/12/01/how-to-disable-cbc-mode-ciphers-in-rhel-8-or-rocky-linux-8/
