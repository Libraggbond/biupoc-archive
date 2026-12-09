---
title: 'ssh-weak-public-key: SSH Host Keys < 2048 Bits Considered Weak'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ssh
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-weak-public-key.yaml
biupoc_url: https://poc.biu.life/ti/XbOSKEK3HY-jxf0G53NqiuGjWSbkQmF4YQSfOwfxtvOCoW2H6chd-1XHf6Hey-DmUgw9FSb1fyoorLdwlKX6DTOVDDtt2Rhf8CLXkkbzTIN2ITRNlA
references:
- https://www.tenable.com/plugins/nessus/153954
- https://www.cisco.com/c/en/us/support/docs/field-notices/725/fn72511.html
- https://serverfault.com/questions/956677/ssh-server-public-key-too-small
- https://access.redhat.com/solutions/5677141
- https://unix.stackexchange.com/questions/426469/openssh-how-to-disallow-weak-2048-bits-rsa-keys
- https://my.f5.com/manage/s/article/K43404629
- https://supportportal.juniper.net/s/article/SSH-Server-Public-Key-Too-Small-reported-on-EX-QFX-devices
- https://kb.netapp.com/on-prem/ontap/Ontap_OS/OS-KBs/Qualys_vulnerability_SSH_server_public_key_too_small
- https://www.tenable.com/plugins/nessus/153954/changelog
- https://projectdiscovery.io/blog/nuclei-templates-v9-8-0-a-leap-forward-in-network-security-scanning
---

# ssh-weak-public-key: SSH Host Keys < 2048 Bits Considered Weak

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XbOSKEK3HY-jxf0G53NqiuGjWSbkQmF4YQSfOwfxtvOCoW2H6chd-1XHf6Hey-DmUgw9FSb1fyoorLdwlKX6DTOVDDtt2Rhf8CLXkkbzTIN2ITRNlA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ssh
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SSH host keys with a bit length below 2048 are deemed weak, posing an increased vulnerability to security threats. Employing robust key lengths is crucial for fortifying the integrity of encrypted communication and thwarting potential exploits.

## PoC

```yaml
id: ssh-weak-public-key

info:
  name: SSH Host Keys < 2048 Bits Considered Weak
  author: pussycat0x
  severity: low
  description: |
    SSH host keys with a bit length below 2048 are deemed weak, posing an increased vulnerability to security threats. Employing robust key lengths is crucial for fortifying the integrity of encrypted communication and thwarting potential exploits.
  reference:
    - https://www.tenable.com/plugins/nessus/153954
  metadata:
    verified: true
    max-request: 2
    shodan-query: product:"OpenSSH"
  tags: enum,js,ssh,misconfig,network,vuln

variables:
  ecdsa_bit: '256' # 256 bytes = 2048 bits
  rsa_bit: '2048' # 2048 bits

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
          - "server_host_key"

      - type: dsl
        dsl:
          - 'len(ecdsa_keylen) != 0 && ecdsa_keylen < ecdsa_bit'
          - 'len(rsa_keylen) !=0 && rsa_keylen < rsa_bit'

    extractors:
      - type: json
        internal: true
        name: ecdsa_keylen
        json:
          - '.DHKeyExchange.server_host_key.ecdsa_public_key.length'

      - type: json
        internal: true
        name: rsa_keylen
        json:
          - '.DHKeyExchange.server_host_key.rsa_public_key.length'
# digest: 4a0a004730450221008ff1bb894bc762d64e4aba254a8e8005be02d108f362f64dda4ecaa946c6c6c802202cb8c57742001babf73e15f6d84bc426ff1eb38db86fe85662d8453dd684ff42:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-weak-public-key-ssh-host-keys-2048-bits-considered-weak.yaml`](../../pocs/2025/2025_ssh-weak-public-key-ssh-host-keys-2048-bits-considered-weak.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ssh/ssh-weak-public-key.yaml
- https://www.tenable.com/plugins/nessus/153954
- https://www.cisco.com/c/en/us/support/docs/field-notices/725/fn72511.html
- https://serverfault.com/questions/956677/ssh-server-public-key-too-small
- https://access.redhat.com/solutions/5677141
- https://unix.stackexchange.com/questions/426469/openssh-how-to-disallow-weak-2048-bits-rsa-keys
- https://my.f5.com/manage/s/article/K43404629
- https://supportportal.juniper.net/s/article/SSH-Server-Public-Key-Too-Small-reported-on-EX-QFX-devices
- https://kb.netapp.com/on-prem/ontap/Ontap_OS/OS-KBs/Qualys_vulnerability_SSH_server_public_key_too_small
- https://www.tenable.com/plugins/nessus/153954/changelog
- https://projectdiscovery.io/blog/nuclei-templates-v9-8-0-a-leap-forward-in-network-security-scanning
