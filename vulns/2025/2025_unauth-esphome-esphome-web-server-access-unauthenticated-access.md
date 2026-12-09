---
title: 'unauth-esphome: ESPHome Web Server access - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ESPHome Web Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-esphome.yaml
biupoc_url: https://poc.biu.life/ti/_h31ArlgiAi0q_NVkymidlhxfM14cvxwW8HRCLdaXlBDUc5qdETtI_J-vS5PvgjwNUOU7yhs7mknOD4hUhdABQEI_7W__HKsS1ICTNg6fPNYiA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-esphome.yaml
- https://community.home-assistant.io/t/cve-2025-57808-web-server-auth-bypass/926710
- https://cyberpress.org/esphome-vulnerability/
- https://cybersecuritynews.com/esphome-web-server-authentication-bypass/
- https://nvd.nist.gov/vuln/detail/CVE-2025-57808
- https://github.com/esphome/esphome/security/advisories/GHSA-mxh2-ccgj-8635
- https://gbhackers.com/esphome-vulnerability/
- https://esphome.io/guides/security_best_practices/
- https://esphome.io/components/web_server/
---

# unauth-esphome: ESPHome Web Server access - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_h31ArlgiAi0q_NVkymidlhxfM14cvxwW8HRCLdaXlBDUc5qdETtI_J-vS5PvgjwNUOU7yhs7mknOD4hUhdABQEI_7W__HKsS1ICTNg6fPNYiA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ESPHome Web Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ESPHome is a powerful smart home devices with simple YAML configuration.

## PoC

```yaml
id: unauth-esphome

info:
  name: ESPHome Web Server access - Unauthenticated Access
  author: pussycat0x
  severity: high
  description: |
    ESPHome is a powerful smart home devices with simple YAML configuration.
  reference:
    - https://esphome.io/components/web_server/
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"ESPHome"
  tags: esphome,iot,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "<title>Dashboard - ESPHome")'
        condition: and
# digest: 490a0046304402200a28977cb53da03157e862c2a093823bfb9d06670f81861df217401fd0265a3802201b2fc4ccd42052bccbd78948471be6723af22640390b7ff68a38c6a17347daa4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-esphome-esphome-web-server-access-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-esphome-esphome-web-server-access-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-esphome.yaml
- https://community.home-assistant.io/t/cve-2025-57808-web-server-auth-bypass/926710
- https://cyberpress.org/esphome-vulnerability/
- https://cybersecuritynews.com/esphome-web-server-authentication-bypass/
- https://nvd.nist.gov/vuln/detail/CVE-2025-57808
- https://github.com/esphome/esphome/security/advisories/GHSA-mxh2-ccgj-8635
- https://gbhackers.com/esphome-vulnerability/
- https://esphome.io/guides/security_best_practices/
- https://esphome.io/components/web_server/
