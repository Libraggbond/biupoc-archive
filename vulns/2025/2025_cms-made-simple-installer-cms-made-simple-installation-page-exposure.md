---
title: 'cms-made-simple-installer: CMS Made Simple Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CMS Made Simple
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cms-made-simple-installer.yaml
biupoc_url: https://poc.biu.life/ti/_78uqW1Ea5wjJ_d3UIow3rYTtUJuc3uEICZ-2AYt7gHA-ZIqB5Mf5a3yorT4rDWah3KCGkiuV5aozcfbKFdxAic_lUaRHyBryjQcFCa2QaZued25J00
references:
- https://docs.cmsmadesimple.org/installation/installing
- https://docs.cmsmadesimple.org/installation/quick-install
- https://www.hostpapa.com/knowledgebase/install-cms-made-simple/
- https://www.icdsoft.com/en/kb/view/1362_installing_cms_made_simple_version_2_2_8
- https://www.tmdhosting.com/tutorials/cms-made-simple/manual-installation.html
- https://forum.cmsmadesimple.org/viewtopic.php?t=114
- https://docs.cmsmadesimple.org/installation/upload-files
- https://installatron.com/cmsmadesimple
- https://nvd.nist.gov/vuln/detail/CVE-2024-27625
- https://www.exploit-db.com/exploits/44192
- https://github.com/advisories/GHSA-wmg6-rx53-j5wr
- https://www.invicti.com/web-application-vulnerabilities/local-file-inclusion-cms-made-simple
- https://www.acunetix.com/vulnerabilities/web/web-server-cache-poisoning-cms-made-simple-v2-x/
---

# cms-made-simple-installer: CMS Made Simple Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_78uqW1Ea5wjJ_d3UIow3rYTtUJuc3uEICZ-2AYt7gHA-ZIqB5Mf5a3yorT4rDWah3KCGkiuV5aozcfbKFdxAic_lUaRHyBryjQcFCa2QaZued25J00) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CMS Made Simple
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed CMS Made Simple Installation page.

## PoC

```yaml
id: cms-made-simple-installer

info:
  name: CMS Made Simple Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed CMS Made Simple Installation page.
  reference:
    - https://www.cmsmadesimple.org/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"CMS Made Simple Install/Upgrade"
  tags: misconfig,install,exposure,cms-made-simple,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "CMS Made Simple Install/Upgrade"

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008ba3c9a4036317c16493d3a42fe2c6d7d65396433ab94f58c1d12692b4dfa06602206bf7148c890971c3bc6c6216019c3d9b9e5c30608fadbd49738bfc6ffc6373a5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cms-made-simple-installer-cms-made-simple-installation-page-exposure.yaml`](../../pocs/2025/2025_cms-made-simple-installer-cms-made-simple-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cms-made-simple-installer.yaml
- https://docs.cmsmadesimple.org/installation/installing
- https://docs.cmsmadesimple.org/installation/quick-install
- https://www.hostpapa.com/knowledgebase/install-cms-made-simple/
- https://www.icdsoft.com/en/kb/view/1362_installing_cms_made_simple_version_2_2_8
- https://www.tmdhosting.com/tutorials/cms-made-simple/manual-installation.html
- https://forum.cmsmadesimple.org/viewtopic.php?t=114
- https://docs.cmsmadesimple.org/installation/upload-files
- https://installatron.com/cmsmadesimple
- https://nvd.nist.gov/vuln/detail/CVE-2024-27625
- https://www.exploit-db.com/exploits/44192
- https://github.com/advisories/GHSA-wmg6-rx53-j5wr
- https://www.invicti.com/web-application-vulnerabilities/local-file-inclusion-cms-made-simple
- https://www.acunetix.com/vulnerabilities/web/web-server-cache-poisoning-cms-made-simple-v2-x/
