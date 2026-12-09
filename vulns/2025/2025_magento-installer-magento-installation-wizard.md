---
title: 'magento-installer: Magento Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: magento
product: magento
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/magento-installer.yaml
biupoc_url: https://poc.biu.life/ti/a84DIBenyNCZc0eVSQwoRV5VzAzsjwGAZlOwS8f7oNbANHcesCfHNxgu9rdXcBAgnchA43syTmeQrEWxBw
references:
- https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/composer
- https://amasty.com/blog/magento-2-installation-guide/
- https://magento.com/tech-resources/download
- https://docs.hypernode.com/ecommerce-applications/magento-2/how-to-enable-the-magento-2-web-setup-wizard.html
- https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview
- https://www.cloudways.com/blog/install-magento-2-composer/
- https://upcloud.com/resources/tutorials/install-magento-open-source-ubuntu/
- https://www.mageplaza.com/kb/how-to-install-magento-2.html
- https://www.terrificminds.com/blogs/magento-installation-and-setup-a-step-by-step-guide
- https://www.mgt-commerce.com/tutorial/installing-magento-2-on-windows/
---

# magento-installer: Magento Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a84DIBenyNCZc0eVSQwoRV5VzAzsjwGAZlOwS8f7oNbANHcesCfHNxgu9rdXcBAgnchA43syTmeQrEWxBw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：magento
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Magento is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: magento-installer

info:
  name: Magento Installation Wizard
  author: DhiyaneshDk
  severity: high
  description: Magento is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:magento:magento:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: magento
    product: magento
    shodan-query: html:"Magento Installation"
  tags: misconfig,magento,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/index.php/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Magento Installation Wizard"
          - "Welcome to Magento's Installation Wizard!"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a0046304402200c393f9fe54bb866028110951b98c362e2c99608c04cff339b094e17e4b9ce9f02207ef212a3fdd85946051d1e66664de0d01853663f5b22c7fa15fef13de99a3a58:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_magento-installer-magento-installation-wizard.yaml`](../../pocs/2025/2025_magento-installer-magento-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/magento-installer.yaml
- https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/composer
- https://amasty.com/blog/magento-2-installation-guide/
- https://magento.com/tech-resources/download
- https://docs.hypernode.com/ecommerce-applications/magento-2/how-to-enable-the-magento-2-web-setup-wizard.html
- https://experienceleague.adobe.com/en/docs/commerce-operations/installation-guide/overview
- https://www.cloudways.com/blog/install-magento-2-composer/
- https://upcloud.com/resources/tutorials/install-magento-open-source-ubuntu/
- https://www.mageplaza.com/kb/how-to-install-magento-2.html
- https://www.terrificminds.com/blogs/magento-installation-and-setup-a-step-by-step-guide
- https://www.mgt-commerce.com/tutorial/installing-magento-2-on-windows/
