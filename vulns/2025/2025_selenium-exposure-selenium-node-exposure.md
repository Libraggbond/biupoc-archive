---
title: 'selenium-exposure: Selenium - Node Exposure'
cve: ''
severity: 高危
type: ''
vendor: selenium
product: Selenium
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/selenium-exposure.yaml
biupoc_url: https://poc.biu.life/ti/QEMIUZyfVu6YgJwXA5JCJ5CUn5ebJlULTFemDkSpKz5kkmHbMKzk9C4EP1lTH8s-_cABxixS6bc
references:
- https://docs.escape.tech/documentation/reference/vulnerabilities/selenium_exposure/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/selenium-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/4455
- https://raw.githubusercontent.com/Ostorlab/known_exploited_vulnerbilities_detectors/main/nuclei/selenium-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/selenium-grid-exposure_28602
---

# selenium-exposure: Selenium - Node Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QEMIUZyfVu6YgJwXA5JCJ5CUn5ebJlULTFemDkSpKz5kkmHbMKzk9C4EP1lTH8s-_cABxixS6bc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Selenium
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Selenium was shown to have an exposed node. If a Selenium node is exposed without any form of authentication, remote command execution could be possible if chromium is configured. By default the port is 4444, still, most of the internet facing are done through reverse proxies.

## PoC

```yaml
id: selenium-exposure

info:
  name: Selenium - Node Exposure
  author: w0Tx
  severity: high
  description: |
    Selenium was shown to have an exposed node. If a Selenium node is exposed without any form of authentication, remote command execution could be possible if chromium is configured. By default the port is 4444, still, most of the internet facing are done through reverse proxies.
  reference:
    - https://nutcrackerssecurity.github.io/selenium.html
    - https://labs.detectify.com/2017/10/06/guest-blog-dont-leave-your-grid-wide-open/
  classification:
    cpe: cpe:2.3:a:selenium:selenium:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: selenium
    product: selenium
    shodan-query: "/wd/hub"
  tags: misconfig,selenium,misconfiguration,rce,chromium,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wd/hub"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'WebDriverRequest'
          - '<title>WebDriver Hub</title>'
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100bed84fbb281c2b85f372cdce060c3a200f4672574aab4329f8af42f0955c7bad02210096c36843abde229e19791825f4e789ff398dbd30f9837480333b8239c6ad950d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_selenium-exposure-selenium-node-exposure.yaml`](../../pocs/2025/2025_selenium-exposure-selenium-node-exposure.yaml)


## 参考链接

- https://docs.escape.tech/documentation/reference/vulnerabilities/selenium_exposure/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/selenium-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/4455
- https://raw.githubusercontent.com/Ostorlab/known_exploited_vulnerbilities_detectors/main/nuclei/selenium-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/selenium-grid-exposure_28602
