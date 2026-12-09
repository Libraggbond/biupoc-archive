---
title: 'wordpress-super-forms: WordPress super-forms Plugin Directory Listing'
cve: ''
severity: 低危
type: ''
vendor: developer-developer
product: wordpress super forms
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-super-forms.yaml
biupoc_url: https://poc.biu.life/ti/V0bo1xTq8hR1Q2mMzSif8e7Et-yo8uzq2mMFb23Hq3b3-ttczgSbJfWSxiiOxJm_Ctx-2h982LwxWrY_PN6-JySUX59b1Aron1Z_b0hQ0kE
references:
- https://super-forms.com/
- https://docs.super-forms.com/
- https://docs.super-forms.com/features/integrations/listings
- https://super-forms.com/listings-add-on-demo/
- https://wordpress.org/plugins/super-forms/
- https://www.cliniquedentairetarga.com/wp-content/plugins/super-forms/
- https://eliteproject.com.ng/wp-content/plugins/super-forms/add-ons/
- https://formidableforms.com/wordpress-directory-plugin/
- https://wordpress.org/plugins/business-directory-plugin/
---

# wordpress-super-forms: WordPress super-forms Plugin Directory Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V0bo1xTq8hR1Q2mMzSif8e7Et-yo8uzq2mMFb23Hq3b3-ttczgSbJfWSxiiOxJm_Ctx-2h982LwxWrY_PN6-JySUX59b1Aron1Z_b0hQ0kE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：wordpress super forms
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for sensitive directories present in the super-forms plugin.

## PoC

```yaml
id: wordpress-super-forms

info:
  name: WordPress super-forms Plugin Directory Listing
  author: pussycat0x
  severity: low
  description: Searches for sensitive directories present in the super-forms plugin.
  reference:
    - https://www.exploit-db.com/ghdb/6776
  metadata:
    max-request: 1
  tags: listing,plugin,edb,wordpress,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/plugins/super-forms/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /wp-content/plugins/super-forms/"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204ef8694920d2bb39b33cad59c2ba3fe3dfee92175bbaef730a63ceccc46ef06b022100b8d3ab4626ce73efed714201975f050622f6c9be686265f6c0cadd970a49632d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wordpress-super-forms-wordpress-super-forms-plugin-directory-listing.yaml`](../../pocs/2025/2025_wordpress-super-forms-wordpress-super-forms-plugin-directory-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-super-forms.yaml
- https://super-forms.com/
- https://docs.super-forms.com/
- https://docs.super-forms.com/features/integrations/listings
- https://super-forms.com/listings-add-on-demo/
- https://wordpress.org/plugins/super-forms/
- https://www.cliniquedentairetarga.com/wp-content/plugins/super-forms/
- https://eliteproject.com.ng/wp-content/plugins/super-forms/add-ons/
- https://formidableforms.com/wordpress-directory-plugin/
- https://wordpress.org/plugins/business-directory-plugin/
