---
title: 'symfony-fragment: Symfony _fragment - Detect'
cve: ''
severity: ''
type: ''
vendor: sensiolabs
product: symfony fragment
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/symfony/symfony-fragment.yaml
biupoc_url: https://poc.biu.life/ti/tEt3mFrwYPHTfzHWQrmLIZYaQxMTkVjEHRVwcS90dQVTQrWnimsPjoR2osubbWLA9we7FkJ4RV7g
references:
- https://blog.lexfo.fr/symfony-secret-fragment.html
- https://medium.com/@bxrowski0x/3-symfony-rce-a-peek-behind-the-curtain-83da5433e149
- https://pentest-tools.com/vulnerabilities-exploits/symfony-fragment-default-key-rce_26032
- https://github.com/ambionics/symfony-exploits/blob/main/symfony-secret-fragments-v2.py
- https://www.tenable.com/plugins/was/112685
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/symphony.html
- https://www.acunetix.com/vulnerabilities/web/symfony-rce-via-weak-predictable-app_secret/
- https://symfony.com/blog/new-in-symfony-2-2-the-new-fragment-sub-framework
- https://www.securitum.com/symfony_profiler_data_leaks_and_remote_code_execution.html
- https://symfonycasts.com/screencast/new-symfony-2.2/fragments-esi-caching
---

# symfony-fragment: Symfony _fragment - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tEt3mFrwYPHTfzHWQrmLIZYaQxMTkVjEHRVwcS90dQVTQrWnimsPjoR2osubbWLA9we7FkJ4RV7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：symfony fragment
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Symfony servers support a "/_fragment" command that allows clients to provide custom PHP commands and return the HTML output.

## PoC

```yaml
id: symfony-fragment

info:
  name: Symfony _fragment - Detect
  author: Palanichamy_perumal,TechbrunchFR
  severity: unknown
  description: |
    Symfony servers support a "/_fragment" command that allows clients to provide custom PHP commands and return the HTML output.
  reference:
    - https://portswigger.net/daily-swig/symfony-based-websites-open-to-rce-attack-research-finds
    - https://medium.com/@m4cddr/how-i-got-rce-in-10-websites-26dd87441f22
    - https://al1z4deh.medium.com/how-i-hacked-28-sites-at-once-rce-5458211048d5
    - https://github.com/ambionics/symfony-exploits
  classification:
    cpe: cpe:2.3:a:sensiolabs:symfony:*:*:*:*:*:*:*:*
    cwe-id: CWE-15,CWE-94
  metadata:
    verified: true
    max-request: 1
    vendor: sensiolabs
    product: symfony
    shodan-query: http.html:"symfony Profiler"
  tags: config,exposure,symfony,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/_fragment'

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "status_code == 403"
          - "contains(body, 'Symfony') || contains(body, '403 Forbidden')"
          - "(\"8b2f83102bc96e5068d36df80301a64d\" == md5(body)) || (\"4df206fbc337c398c3b669172934c8cb\" == md5(body))"
        condition: and
# digest: 4b0a00483046022100c3a6f08252f0bc0753a3612af06e6cbc6cd3304ef59973b6c3528faf92bee49c022100c431ceddca474b2e98d6c4ab78161adbb2217fab0691bfa131e9d6971f421bf0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_symfony-fragment-symfony-fragment-detect.yaml`](../../pocs/2025/2025_symfony-fragment-symfony-fragment-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/symfony/symfony-fragment.yaml
- https://blog.lexfo.fr/symfony-secret-fragment.html
- https://medium.com/@bxrowski0x/3-symfony-rce-a-peek-behind-the-curtain-83da5433e149
- https://pentest-tools.com/vulnerabilities-exploits/symfony-fragment-default-key-rce_26032
- https://github.com/ambionics/symfony-exploits/blob/main/symfony-secret-fragments-v2.py
- https://www.tenable.com/plugins/was/112685
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/symphony.html
- https://www.acunetix.com/vulnerabilities/web/symfony-rce-via-weak-predictable-app_secret/
- https://symfony.com/blog/new-in-symfony-2-2-the-new-fragment-sub-framework
- https://www.securitum.com/symfony_profiler_data_leaks_and_remote_code_execution.html
- https://symfonycasts.com/screencast/new-symfony-2.2/fragments-esi-caching
