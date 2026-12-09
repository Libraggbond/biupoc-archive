---
title: 'domcfg-page: Lotus Domino Configuration Page'
cve: ''
severity: 低危
type: ''
vendor: ibm
product: Lotus Domino
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/domcfg-page.yaml
biupoc_url: https://poc.biu.life/ti/RbxcpR9nka64tSXo96bJAYWhyoQL_XMOLoBdXynZWT0hxeZr9jOwYg3XKMD8ZuchFTvFQPr3MVoRn_H1EGMRtQKdpg
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/domcfg-page.yaml
- https://help.hcl-software.com/domino/10.0.1/admin/conf_customizingthehtmlloginform_t.html
- https://ds-infolib.hcltechsw.com/ldd/dominowiki.nsf/dx/Customizing_the_HTML_login_formd901
- https://help.hcl-software.com/domino/10.0.1/admin/conf_creatingthedominoconfigurationdatabase_t.html
- https://gunawantw.wordpress.com/2015/04/12/sample-domino-custom-login-form/
- https://medium.com/@ar_hawk/how-a-misconfigured-lotus-domino-server-can-lead-to-disclosure-of-pii-data-of-employees-badad691dad
- https://www.experts-exchange.com/questions/21068145/Custom-login-form-for-Domino-Web-Access.html
- https://aacable.wordpress.com/2012/10/10/howto-enable-webmail-inotes-in-ibm-lotus-domain-8-5/
- https://ds-infolib.hcltechsw.com/ldd/ndseforum.nsf/xpTopicThread.xsp?documentId=96282F8F2C534EC785257E0B0060D30A
- https://github.com/sobinge/nuclei-templates
---

# domcfg-page: Lotus Domino Configuration Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RbxcpR9nka64tSXo96bJAYWhyoQL_XMOLoBdXynZWT0hxeZr9jOwYg3XKMD8ZuchFTvFQPr3MVoRn_H1EGMRtQKdpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Lotus Domino
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Lotus Domino configuration file is exposed.

## PoC

```yaml
id: domcfg-page

info:
  name: Lotus Domino Configuration Page
  author: gevakun
  severity: low
  description: Lotus Domino configuration file is exposed.
  reference:
    - https://twitter.com/Wh11teW0lf/status/1295594085445709824
  metadata:
    max-request: 1
  tags: exposure,lotus,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/domcfg.nsf"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - Web Server Configuration
          - Mapping
          - Mappings
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022048509af3b25c403bf03778d76b1ba63ce0a52d64c3e3fdc175c3851560d78915022100beafbd3ad68f2b299d24d259da95c8779330fba5963471207d6e6b1ae1f6c945:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_domcfg-page-lotus-domino-configuration-page.yaml`](../../pocs/2025/2025_domcfg-page-lotus-domino-configuration-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/domcfg-page.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/domcfg-page.yaml
- https://help.hcl-software.com/domino/10.0.1/admin/conf_customizingthehtmlloginform_t.html
- https://ds-infolib.hcltechsw.com/ldd/dominowiki.nsf/dx/Customizing_the_HTML_login_formd901
- https://help.hcl-software.com/domino/10.0.1/admin/conf_creatingthedominoconfigurationdatabase_t.html
- https://gunawantw.wordpress.com/2015/04/12/sample-domino-custom-login-form/
- https://medium.com/@ar_hawk/how-a-misconfigured-lotus-domino-server-can-lead-to-disclosure-of-pii-data-of-employees-badad691dad
- https://www.experts-exchange.com/questions/21068145/Custom-login-form-for-Domino-Web-Access.html
- https://aacable.wordpress.com/2012/10/10/howto-enable-webmail-inotes-in-ibm-lotus-domain-8-5/
- https://ds-infolib.hcltechsw.com/ldd/ndseforum.nsf/xpTopicThread.xsp?documentId=96282F8F2C534EC785257E0B0060D30A
- https://github.com/sobinge/nuclei-templates
