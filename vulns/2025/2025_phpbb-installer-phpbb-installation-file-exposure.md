---
title: 'phpbb-installer: phpBB Installation File Exposure'
cve: ''
severity: 高危
type: ''
vendor: phpbb
product: phpBB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpbb-installer.yaml
biupoc_url: https://poc.biu.life/ti/wYsCNPcWthoUD7xHiiGkmOphlOBQ9-63JTGyb3KsdcaH1H59BNFYgw_DBJt_cLycNk18x4cr3TKiWWQw5uj96_0NoyNO
references:
- https://s4e.io/tools/phpbb-installation-page-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.phpbb.com/community/docs/INSTALL.html
- https://www.phpbb.com/support/docs/en/3.2/ug/quickstart/installation/
- https://www.cloudways.com/blog/install-phpbb/
- https://www.hostinger.com/tutorials/how-to-install-phpbb
---

# phpbb-installer: phpBB Installation File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wYsCNPcWthoUD7xHiiGkmOphlOBQ9-63JTGyb3KsdcaH1H59BNFYgw_DBJt_cLycNk18x4cr3TKiWWQw5uj96_0NoyNO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phpBB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

phpBB is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: phpbb-installer

info:
  name: phpBB Installation File Exposure
  author: DhiyaneshDk
  severity: high
  description: phpBB is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:phpbb:phpbb:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: phpbb
    product: phpbb
    shodan-query: html:"Installation Panel"
  tags: misconfig,phpbb,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/app.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Installation Panel"
          - "Introduction"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fadfbcf851e59068aeaa4ce9acc328ed30612f94bac3b8f7a80fe1711e6a2f280220393af3b3a0b321a28b55dcd045c4e967d87dfaf0ea751b8426bea0b0af45ce83:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpbb-installer-phpbb-installation-file-exposure.yaml`](../../pocs/2025/2025_phpbb-installer-phpbb-installation-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpbb-installer.yaml
- https://s4e.io/tools/phpbb-installation-page-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.phpbb.com/community/docs/INSTALL.html
- https://www.phpbb.com/support/docs/en/3.2/ug/quickstart/installation/
- https://www.cloudways.com/blog/install-phpbb/
- https://www.hostinger.com/tutorials/how-to-install-phpbb
