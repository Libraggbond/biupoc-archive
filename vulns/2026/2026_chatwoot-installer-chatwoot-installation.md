---
title: 'chatwoot-installer: Chatwoot - Installation'
cve: ''
severity: 高危
type: ''
vendor: chatwoot
product: chatwoot-installer
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/chatwoot-installer.yaml
biupoc_url: https://poc.biu.life/ti/ssgomt79df7wbC8jNc9gE3QsH47Goz5xsTJxEmy3eA0S_UvwjveEK3JHxhtuuXEfbRgmC292tLyd
references:
- https://developers.chatwoot.com/self-hosted
- https://developers.chatwoot.com/self-hosted/deployment/linux-vm
- https://www.chatwoot.com/deploy/
- https://github.com/chatwoot/chatwoot/blob/develop/deployment/setup_20.04.sh
- https://github.com/dipqi/chatwoot-installer-with-cloudflare-tunnel
- https://www.ramnode.com/guides/chatwoot
- https://mariushosting.com/how-to-install-chatwoot-on-your-synology-nas/
---

# chatwoot-installer: Chatwoot - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ssgomt79df7wbC8jNc9gE3QsH47Goz5xsTJxEmy3eA0S_UvwjveEK3JHxhtuuXEfbRgmC292tLyd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：chatwoot-installer
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Detected chatwoot instance with the initial installation onboarding page accessible at /installation/onboarding, enabling unauthenticated users to create the first Super Admin account and gain full platform control.

## PoC

```yaml
id: chatwoot-installer

info:
  name: Chatwoot - Installation
  author: 0x_Akoko
  severity: high
  description: |
   Detected chatwoot instance with the initial installation onboarding page accessible at /installation/onboarding, enabling unauthenticated users to create the first Super Admin account and gain full platform control.
  reference:
    - https://github.com/chatwoot/chatwoot
    - https://www.chatwoot.com/docs/self-hosted/monitoring/super-admin-sidekiq
  metadata:
    verified: true
    max-request: 1
    vendor: chatwoot
    product: chatwoot
    shodan-query: http.title:"SuperAdmin | Chatwoot"
    fofa-query: title="SuperAdmin | Chatwoot"
  tags: misconfig,install,exposure,chatwoot,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}/installation/onboarding"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "SuperAdmin | Chatwoot", "Howdy, Welcome to Chatwoot", "Finish Setup")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a0047304502205a5b73d304c5b4df9151fd2e08e109b7cd7af713838b522b7f1448ad83b076d3022100dc746886bd09b29bf13f2c0431b44c1e6e0eb2908582c8f35389bbf2dead8feb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_chatwoot-installer-chatwoot-installation.yaml`](../../pocs/2026/2026_chatwoot-installer-chatwoot-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/chatwoot-installer.yaml
- https://developers.chatwoot.com/self-hosted
- https://developers.chatwoot.com/self-hosted/deployment/linux-vm
- https://www.chatwoot.com/deploy/
- https://github.com/chatwoot/chatwoot/blob/develop/deployment/setup_20.04.sh
- https://github.com/dipqi/chatwoot-installer-with-cloudflare-tunnel
- https://www.ramnode.com/guides/chatwoot
- https://mariushosting.com/how-to-install-chatwoot-on-your-synology-nas/
