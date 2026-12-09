---
title: 'jolokia-createstandardhost-rce: Jolokia file write to RCE jfr'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Jolokia
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jolokia/jolokia-createstandardhost-rce.yaml
biupoc_url: https://poc.biu.life/ti/8nG0cIdPeyx89eAM9pdvoKbK9li-biNRtmgQX_qFY0ltaA66U3-Seva6ty-W6wrfvEki2TEYOPmkNfsIo7yw1KSHVD0vbsw-T1W6r8Ra5Byj
references:
- https://github.com/laluka/jolokia-exploitation-toolkit/blob/main/exploits/file-write-to-rce-vhost-jfr.md
- https://pentest-tools.com/vulnerabilities-exploits/jolokia-file-write-to-rce-jfr_26028
- https://github.com/laluka/jolokia-exploitation-toolkit
- https://thinkloveshare.com/hacking/ssrf_to_rce_with_jolokia_and_mbeans/
- https://thinkloveshare.com/hacking/shells_with_jolokia_exploitation_toolkit/
---

# jolokia-createstandardhost-rce: Jolokia file write to RCE jfr

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8nG0cIdPeyx89eAM9pdvoKbK9li-biNRtmgQX_qFY0ltaA66U3-Seva6ty-W6wrfvEki2TEYOPmkNfsIo7yw1KSHVD0vbsw-T1W6r8Ra5Byj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jolokia
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

File read and file write to RCE by deploying a vhost with MBeanFactory/createStandardHost and DiagnosticCommand/jfrStart

## PoC

```yaml
id: jolokia-createstandardhost-rce

info:
  name: Jolokia file write to RCE jfr
  author: laluka,pathtaga,idealphase
  severity: critical
  description: File read and file write to RCE by deploying a vhost with MBeanFactory/createStandardHost and DiagnosticCommand/jfrStart
  reference:
    - https://github.com/laluka/jolokia-exploitation-toolkit
  classification:
    cwe-id: CWE-15,CWE-94
  tags: jolokia,rce,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/jolokia/list"
      - "{{BaseURL}}/actuator/jolokia/list"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "\"desc\":\"Create a new StandardHost\""
          - "\"desc\":\"Array of Diagnostic Commands Arguments and Options\""
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402204c3cc1c3ea5225ae418a3ac7ec557cf0b2b8d2a3c12cc7776b2fc70a8737a18302203026eae551518bac26da737d2edef412d86aef292dd72b18d70aa2d6c61e5587:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jolokia-createstandardhost-rce-jolokia-file-write-to-rce-jfr.yaml`](../../pocs/2025/2025_jolokia-createstandardhost-rce-jolokia-file-write-to-rce-jfr.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jolokia/jolokia-createstandardhost-rce.yaml
- https://github.com/laluka/jolokia-exploitation-toolkit/blob/main/exploits/file-write-to-rce-vhost-jfr.md
- https://pentest-tools.com/vulnerabilities-exploits/jolokia-file-write-to-rce-jfr_26028
- https://github.com/laluka/jolokia-exploitation-toolkit
- https://thinkloveshare.com/hacking/ssrf_to_rce_with_jolokia_and_mbeans/
- https://thinkloveshare.com/hacking/shells_with_jolokia_exploitation_toolkit/
