---
title: 'home-assistant-installer: Home Assistant - Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: home-assistant
product: home-assistant
published: '2026-12-04'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/home-assistant-installer.yaml
biupoc_url: https://poc.biu.life/ti/PLlVbZO3e3R-hW7VIKLclqjghJQraSP-yIv6q5wSDBVgkT0ulAJ2tOUVP-4B6iyPoOCGimbtYDsTNhV4F4EJtkkTFSSNnw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/home-assistant-installer.yaml
---

# home-assistant-installer: Home Assistant - Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PLlVbZO3e3R-hW7VIKLclqjghJQraSP-yIv6q5wSDBVgkT0ulAJ2tOUVP-4B6iyPoOCGimbtYDsTNhV4F4EJtkkTFSSNnw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：home-assistant
- **收录日期**：2026-12-04
- **PoC 状态**：Public

## 描述

Home Assistant contains an installer exposure caused by the onboarding API accepting a new owner account without authentication until the first user is created, letting remote attackers become the owner and take full control of the smart home and its connected devices.

## PoC

```yaml
id: home-assistant-installer

info:
  name: Home Assistant - Installer Exposure
  author: s4e-io
  severity: high
  description: |
    Home Assistant contains an installer exposure caused by the onboarding API accepting a new owner account without authentication until the first user is created, letting remote attackers become the owner and take full control of the smart home and its connected devices.
  reference:
    - https://github.com/home-assistant/core/blob/2026.11.2/homeassistant/components/onboarding/views.py
    - https://www.home-assistant.io/getting-started/onboarding/
    - https://www.home-assistant.io/installation/linux
  classification:
    cpe: cpe:2.3:a:home-assistant:home-assistant:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    verified: true
    vendor: home-assistant
    product: home-assistant
    shodan-query: http.title:"Home Assistant"
    fofa-query: title="Home Assistant"
  tags: misconfig,exposure,install,homeassistant

flow: http(1) && http(2)

http:
  - raw:
      - |
        GET /manifest.json HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "\"name\":\"Home Assistant\"", "Home automation platform that puts local control and privacy first")'
          - 'contains(content_type, "application/manifest+json")'
          - 'status_code == 200'
        condition: and
        internal: true

  - raw:
      - |
        GET /api/onboarding HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'regex("\\{\\s*\"step\"\\s*:\\s*\"user\"\\s*,\\s*\"done\"\\s*:\\s*false\\s*\\}", body)'
          - 'contains(body, "\"core_config\"")'
          - 'contains(content_type, "json")'
          - 'status_code == 200'
        condition: and
# digest: 4b0a00483046022100844f3d20e657840255fedc91fae3d8d5e9a340dbedd421f7ab89b625ed77f05f022100c277e713f0d323e9a18f8b7467e40e98853611802808b8f19ab4b09aea228430:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_home-assistant-installer-home-assistant-installer-exposure.yaml`](../../pocs/2026/2026_home-assistant-installer-home-assistant-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/home-assistant-installer.yaml
