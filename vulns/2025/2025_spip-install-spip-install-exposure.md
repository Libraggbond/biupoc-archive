---
title: 'spip-install: SPIP Install - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: SPIP Install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/spip-install.yaml
biupoc_url: https://poc.biu.life/ti/imzLPNElEj1HlX6pBWbNEHjbixAzXxZqdj_8ScqNdhq2vkpt0OEkIMW-o4MpHoMLb4WRudEFS_E
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.spip.net/en_article6827.html
- https://www.spip.net/en_rubrique32.html
- https://help.ovhcloud.com/csm/en-web-hosting-install-spip?id=kb_article_view&sysparm_article=KB0062362
- https://installatron.com/spip/install
- https://github.com/PaulSec/SPIPScan
- https://thinkloveshare.com/hacking/spip_preauth_rce_2024_part_1_the_feather/
- https://chocapikk.com/posts/2026/spip-plugins-vulnerabilities/
- https://www.exploit-db.com/exploits/51536
- https://github.com/Chocapikk/CVE-2024-7954
---

# spip-install: SPIP Install - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/imzLPNElEj1HlX6pBWbNEHjbixAzXxZqdj_8ScqNdhq2vkpt0OEkIMW-o4MpHoMLb4WRudEFS_E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SPIP Install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SPIP is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: spip-install

info:
  name: SPIP Install - Exposure
  author: DhiyaneshDK
  severity: high
  description: SPIP is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: "true"
    max-request: 1
  tags: exposure,spip,install,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ecrire/?exec=install"

    host-redirects: true
    max-redirects: 1

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Installing publication system..."
          - "SPIP"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204e41bfa1022a3a2704f004ce59163479823ca9a5b4a2cf5ef38580dc0291102f02210081de62c16f9b7c9ee607aa717f93de706c4a32b0a066e6f5258d7837f483af1b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_spip-install-spip-install-exposure.yaml`](../../pocs/2025/2025_spip-install-spip-install-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/spip-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.spip.net/en_article6827.html
- https://www.spip.net/en_rubrique32.html
- https://help.ovhcloud.com/csm/en-web-hosting-install-spip?id=kb_article_view&sysparm_article=KB0062362
- https://installatron.com/spip/install
- https://github.com/PaulSec/SPIPScan
- https://thinkloveshare.com/hacking/spip_preauth_rce_2024_part_1_the_feather/
- https://chocapikk.com/posts/2026/spip-plugins-vulnerabilities/
- https://www.exploit-db.com/exploits/51536
- https://github.com/Chocapikk/CVE-2024-7954
