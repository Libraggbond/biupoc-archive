---
title: 'sabnzbd-unauth-access: SABnzbd - Unauthenticated Web Interface Access'
cve: ''
severity: 高危
type: ''
vendor: sabnzbd
product: SABnzbd
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sabnzbd/sabnzbd-unauth-access.yaml
biupoc_url: https://poc.biu.life/ti/h6PwY7G8nvmg-Pu-nqErfjVgrvgFti2bNGwG4btCC0OHQdkLYWan2HtQ22d2nR1SZYi42y68I7oR6Z1wDm_c8q7WhlbCL_le0-1jmTdToyVCzdrD
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sabnzbd/sabnzbd-unauth-access.yaml
- https://pentest-tools.com/vulnerabilities-exploits/sabnzbd-unauthenticated-web-interface-access_29139
- https://s4e.io/tools/sabnzbd-unauthenticated-web-interface-access-detection-scanner
- https://sabnzbd.org/wiki/extra/access-denied.html
---

# sabnzbd-unauth-access: SABnzbd - Unauthenticated Web Interface Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h6PwY7G8nvmg-Pu-nqErfjVgrvgFti2bNGwG4btCC0OHQdkLYWan2HtQ22d2nR1SZYi42y68I7oR6Z1wDm_c8q7WhlbCL_le0-1jmTdToyVCzdrD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SABnzbd
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

Detected SABnzbd found with the web interface accessible without authentication. The config page is exposed without login, leaking the API key, config file path, server parameters, and system information to unauthenticated users.

## PoC

```yaml
id: sabnzbd-unauth-access

info:
  name: SABnzbd - Unauthenticated Web Interface Access
  author: 0x_Akoko
  severity: high
  description: |
   Detected SABnzbd found with the web interface accessible without authentication. The config page is exposed without login, leaking the API key, config file path, server parameters, and system information to unauthenticated users.
  reference:
    - https://sabnzbd.org/wiki/extra/access-denied.html
    - https://sabnzbd.org/wiki/configuration/4.5/api
  classification:
    cwe-id: CWE-306
  metadata:
    max-request: 1
    verified: true
    shodan-query: http.title:"SABnzbd"
    fofa-query: title="SABnzbd"
  tags: sabnzbd,unauth,misconfig,exposure,iot

http:
  - method: GET
    path:
      - "{{BaseURL}}/config/"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "var sabSession =", "configTranslate", "SABnzbd Config")'
          - 'contains(content_type, "text/html")'
        condition: and
# digest: 4a0a004730450220468613bb79b5633b1acac526b62e91483a25d5c543ee7d589544b9e68306000b022100f1c9c24379d9d0296f1fef17c13c36e0727c08cb76afafed694e8cbd165cc3a8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_sabnzbd-unauth-access-sabnzbd-unauthenticated-web-interface-access.yaml`](../../pocs/2026/2026_sabnzbd-unauth-access-sabnzbd-unauthenticated-web-interface-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sabnzbd/sabnzbd-unauth-access.yaml
- https://pentest-tools.com/vulnerabilities-exploits/sabnzbd-unauthenticated-web-interface-access_29139
- https://s4e.io/tools/sabnzbd-unauthenticated-web-interface-access-detection-scanner
- https://sabnzbd.org/wiki/extra/access-denied.html
