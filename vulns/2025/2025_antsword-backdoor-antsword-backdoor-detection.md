---
title: 'antsword-backdoor: AntSword Backdoor Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: AntSword Backdoor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/backdoor/antsword-backdoor.yaml
biupoc_url: https://poc.biu.life/ti/cP6Zt0hVYMVSuYWwUm3ukdAMZyvz3OQcARGxnq9IHHYP6XwkP1fEgsZzA6I0FmoBL6pxRVpDB7iwIAvedSM
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/backdoor/antsword-backdoor.yaml
- https://s4e.io/tools/antsword-backdoor-vulnerability-detection-scanner
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/antsword-backdoor.yaml
- https://www.trendmicro.com/vinfo/us/threat-encyclopedia/malware/backdoor.java.antsword.sab
- https://apt.etda.or.th/cgi-bin/listgroups.cgi?t=AntSword
- https://github.com/projectdiscovery/nuclei-templates
- https://threats.wiz.io/all-tools/antsword
---

# antsword-backdoor: AntSword Backdoor Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cP6Zt0hVYMVSuYWwUm3ukdAMZyvz3OQcARGxnq9IHHYP6XwkP1fEgsZzA6I0FmoBL6pxRVpDB7iwIAvedSM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：AntSword Backdoor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An AntSword application backdoor shell was discovered.

## PoC

```yaml
id: antsword-backdoor

info:
  name: AntSword Backdoor Detection
  author: ffffffff0x
  severity: critical
  description: An AntSword application backdoor shell was discovered.
  remediation: Reinstall AnstSword on a new system due to the target system's compromise. Follow best practices for securing PHP servers/applications via the php.ini and other mechanisms.
  reference:
    - https://github.com/AntSwordProject/AntSword-Labs/tree/master/bypass_disable_functions/9
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cvss-score: 10
    cwe-id: CWE-553
  metadata:
    max-request: 1
  tags: backdoor,antsword,vuln

http:
  - method: POST
    path:
      - "{{BaseURL}}/.antproxy.php"

    headers:
      Content-Type: application/x-www-form-urlencoded

    body: 'ant=echo md5("antproxy.php");'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "951d11e51392117311602d0c25435d7f"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f09b74589098cae216fdc43b6d72324266a41344ae871c6e6dfe9c84e75cff9502210088af9b34494763a16c7b98ecb31b57b79d0383af38ecf62545327d93a5c2d7f7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_antsword-backdoor-antsword-backdoor-detection.yaml`](../../pocs/2025/2025_antsword-backdoor-antsword-backdoor-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/backdoor/antsword-backdoor.yaml
- https://s4e.io/tools/antsword-backdoor-vulnerability-detection-scanner
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/antsword-backdoor.yaml
- https://www.trendmicro.com/vinfo/us/threat-encyclopedia/malware/backdoor.java.antsword.sab
- https://apt.etda.or.th/cgi-bin/listgroups.cgi?t=AntSword
- https://github.com/projectdiscovery/nuclei-templates
- https://threats.wiz.io/all-tools/antsword
