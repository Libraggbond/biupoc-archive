---
title: 'ansible-config-disclosure: Ansible Configuration Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ansible
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ansible-config-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/9c5PrtRjq7QQVDjeBgbG0KGLE8d7SLpOp8rlgcfkwHmgbSjNOG9V7po48yjggicWwEz9BMbCsgeBPFiGrdioGy60sDsgfj0GfSZOsbB-
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ansible-config-disclosure.yaml
- https://github.com/Vulker111/JS-SCAN/blob/main/ansible-config-disclosure.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/ansible_config_exposure/
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://beaglesecurity.com/blog/vulnerability/ansible-configuration-exposure.html
---

# ansible-config-disclosure: Ansible Configuration Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9c5PrtRjq7QQVDjeBgbG0KGLE8d7SLpOp8rlgcfkwHmgbSjNOG9V7po48yjggicWwEz9BMbCsgeBPFiGrdioGy60sDsgfj0GfSZOsbB-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ansible
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ansible configuration page was detected.

## PoC

```yaml
id: ansible-config-disclosure

info:
  name: Ansible Configuration Page - Detect
  author: pdteam
  severity: medium
  description: Ansible configuration page was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/ansible.cfg'

    matchers:
      - type: word
        words:
          - '[defaults]'
          - '[inventory]'
        condition: and
# digest: 490a00463044022002fffb17510f97df127622eb2c38aa569b61161732371c5ae36f6396802d861602203a29add3e3b4e70dc2b4c98f64f101b9377ff86d14d9fe2beb0a9c0d8ac489d5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ansible-config-disclosure-ansible-configuration-page-detect.yaml`](../../pocs/2025/2025_ansible-config-disclosure-ansible-configuration-page-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ansible-config-disclosure.yaml
- https://github.com/Vulker111/JS-SCAN/blob/main/ansible-config-disclosure.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/ansible_config_exposure/
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://beaglesecurity.com/blog/vulnerability/ansible-configuration-exposure.html
