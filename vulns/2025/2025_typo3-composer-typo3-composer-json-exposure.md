---
title: 'typo3-composer: Typo3 composer.json Exposure'
cve: ''
severity: 低危
type: ''
vendor: typo3
product: typo3 composer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/typo3-composer.yaml
biupoc_url: https://poc.biu.life/ti/MIubTHeONYCmJe7Io1yktf4cN7f2fiQ15KUJCGyy29EcHIA_TW2I8guTw0RGbOHBb3uJQ05NkOIZwg
references:
- https://docs.typo3.org/m/typo3/reference-coreapi/13.4/en-us/ExtensionArchitecture/FileStructure/ComposerJson.html
- https://docs.typo3.org/permalink/t3coreapi:files-composer-json
- https://www.webconsulting.at/en/blog/typo3-security-hardening-guide
- https://typo3.org/security
- https://docs.typo3.org/m/typo3/reference-coreapi/main/en-us/Security/TypesOfThreats/Index.html
- https://b13.com/core-insights/typo3-and-composer-weve-come-a-long-way
- https://daniel-siepmann.de/typo3-composer-best-practices.html
- https://www.invicti.com/web-application-vulnerabilities/typo3-sensitive-files
- https://t3planet.de/en/blog/guide-typo3-composer/
- https://get.typo3.org/misc/composer/repository
---

# typo3-composer: Typo3 composer.json Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MIubTHeONYCmJe7Io1yktf4cN7f2fiQ15KUJCGyy29EcHIA_TW2I8guTw0RGbOHBb3uJQ05NkOIZwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：typo3 composer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The web application is based on Typo3 CMS. A sensitive file has been found. Access to such files must be restricted, as it may lead to disclosure of sensitive information about the web application.

## PoC

```yaml
id: typo3-composer

info:
  name: Typo3 composer.json Exposure
  author: 0x_Akoko
  severity: low
  description: |
    The web application is based on Typo3 CMS. A sensitive file has been found. Access to such files must be restricted, as it may lead to disclosure of sensitive information about the web application.
  reference:
    - https://docs.typo3.org/c/typo3/cms-core/main/en-us/Changelog/9.0/Breaking-83302-ComposerRestrictsInstallationOfTypo3cms.html
  classification:
    cpe: cpe:2.3:a:typo3:typo3:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: typo3
    product: typo3
    shodan-query: "X-TYPO3-Parsetime: 0ms"
  tags: typo3,cms,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/typo3/sysext/install/composer.json'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "The Install Tool mounted as the module Tools>Install in TYPO3."
          - "typo3-cms-framework"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bbf1b71ede7eb39d44fc2424530a8c82e6490c91212f6b3331c9aa708a90abc9022018c27f604836dae2f3b78c1f0eb7f2f47c0c316c73e127833a9b9f3c23ff2833:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_typo3-composer-typo3-composer-json-exposure.yaml`](../../pocs/2025/2025_typo3-composer-typo3-composer-json-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/typo3-composer.yaml
- https://docs.typo3.org/m/typo3/reference-coreapi/13.4/en-us/ExtensionArchitecture/FileStructure/ComposerJson.html
- https://docs.typo3.org/permalink/t3coreapi:files-composer-json
- https://www.webconsulting.at/en/blog/typo3-security-hardening-guide
- https://typo3.org/security
- https://docs.typo3.org/m/typo3/reference-coreapi/main/en-us/Security/TypesOfThreats/Index.html
- https://b13.com/core-insights/typo3-and-composer-weve-come-a-long-way
- https://daniel-siepmann.de/typo3-composer-best-practices.html
- https://www.invicti.com/web-application-vulnerabilities/typo3-sensitive-files
- https://t3planet.de/en/blog/guide-typo3-composer/
- https://get.typo3.org/misc/composer/repository
