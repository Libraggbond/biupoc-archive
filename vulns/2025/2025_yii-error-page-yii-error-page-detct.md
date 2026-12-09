---
title: 'yii-error-page: Yii Error Page - Detct'
cve: ''
severity: ''
type: ''
vendor: yii_software
product: yii-error-page
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/yii-error-page.yaml
biupoc_url: https://poc.biu.life/ti/bnl_WQZwh6UgCiNtUZttuvul8eZuulnOsI65c6rgFUa3DXxe2Vls4EEBS7jVuhUvucdyX8gdcFH0HQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/yii-error-page.yaml
---

# yii-error-page: Yii Error Page - Detct

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bnl_WQZwh6UgCiNtUZttuvul8eZuulnOsI65c6rgFUa3DXxe2Vls4EEBS7jVuhUvucdyX8gdcFH0HQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：yii-error-page
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Yii (An application framework to handle and manage errors) error page detected.

## PoC

```yaml
id: yii-error-page

info:
  name: Yii Error Page - Detct
  author: DhiyaneshDk
  severity: unknown
  description: Yii (An application framework to handle and manage errors) error page detected.
  classification:
    cpe: cpe:2.3:a:yii_software:yii:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: yii_software
    product: yii
    shodan-query: html:"yii\base\ErrorException"
  tags: exposure,yii,logs,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>yii\base\ErrorException</title>'

      - type: status
        status:
          - 500
# digest: 490a0046304402202a9eaf82ec101084357b54523da680ee20f37d7f70c93337394e00ba0380b221022058a45b9754183c52c11363ad4f9e83e67039df55775932d07ffda119b8d3c139:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_yii-error-page-yii-error-page-detct.yaml`](../../pocs/2025/2025_yii-error-page-yii-error-page-detct.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/yii-error-page.yaml
