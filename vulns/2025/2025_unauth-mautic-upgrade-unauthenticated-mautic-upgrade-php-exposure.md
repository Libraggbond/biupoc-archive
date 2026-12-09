---
title: 'unauth-mautic-upgrade: Unauthenticated Mautic Upgrade.php Exposure'
cve: ''
severity: 高危
type: ''
vendor: acquia
product: mautic
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-mautic-upgrade.yaml
biupoc_url: https://poc.biu.life/ti/JrtJBAkI4dYNnu9W-YHQ9RnRIk5t1FhicIOHLZn3ZZ2b9rFum3556JpvG5KXBYseStE6sjkzSpECLBhJ2cCj5_mqCDSwZwR71Ic3giw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauth-mautic-upgrade.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=688f0e4addc92f92705e07edede09d0f242be9bc+34
- https://www.miggo.io/vulnerability-database/cve/CVE-2022-25770
- https://advisories.gitlab.com/composer/mautic/core/CVE-2022-25768/
- https://forum.mautic.org/t/mautic-stopped-running-this-morning-maybe-hacked/29866
---

# unauth-mautic-upgrade: Unauthenticated Mautic Upgrade.php Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JrtJBAkI4dYNnu9W-YHQ9RnRIk5t1FhicIOHLZn3ZZ2b9rFum3556JpvG5KXBYseStE6sjkzSpECLBhJ2cCj5_mqCDSwZwR71Ic3giw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mautic
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Upgrade.php page in Mautic is exposed.

## PoC

```yaml
id: unauth-mautic-upgrade

info:
  name: Unauthenticated Mautic Upgrade.php Exposure
  author: huowuzhao
  severity: high
  description: Upgrade.php page in Mautic is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Mautic"
  tags: misconfig,unauth,mautic,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/upgrade.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Upgrade Mautic'
          - 'Click here to start upgrade'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100afbe3592b366a4351beb49b3509c0e30227e33932a0258d881bdd06ef6e9ec68022100ee854e980a1958e704cd35fee24ed26e500916d037a08c7d565ad0d420151e27:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-mautic-upgrade-unauthenticated-mautic-upgrade-php-exposure.yaml`](../../pocs/2025/2025_unauth-mautic-upgrade-unauthenticated-mautic-upgrade-php-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-mautic-upgrade.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauth-mautic-upgrade.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=688f0e4addc92f92705e07edede09d0f242be9bc+34
- https://www.miggo.io/vulnerability-database/cve/CVE-2022-25770
- https://advisories.gitlab.com/composer/mautic/core/CVE-2022-25768/
- https://forum.mautic.org/t/mautic-stopped-running-this-morning-maybe-hacked/29866
