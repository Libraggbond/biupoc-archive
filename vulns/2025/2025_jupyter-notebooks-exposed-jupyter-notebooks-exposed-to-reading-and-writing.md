---
title: 'jupyter-notebooks-exposed: Jupyter notebooks exposed to reading and writing'
cve: ''
severity: 高危
type: ''
vendor: jupyter
product: jupyter notebooks
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jupyter-notebooks-exposed.yaml
biupoc_url: https://poc.biu.life/ti/MSynrjqWp8WsQS38JuZOhc5nBi53zMcJcDHFA56y5Z9VloUUdrcImaLBDVe6jZR0i8eY0KpnYY8Ty4djXzkvoOgxxDYgXpZG0XWFyzAsvgui
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jupyter-notebooks-exposed.yaml
- https://cybersecuritynews.com/hackers-use-discord-for-cc/
- https://thecyberexpress.com/panamorfi-minecraft-ddos-package-jupyter-discord/
- https://www.linkedin.com/posts/luca-teglia-computer-engineer_hackers-use-discord-for-cc-to-exploit-jupyter-activity-7120892515188121600-ikxe
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.0.7
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
---

# jupyter-notebooks-exposed: Jupyter notebooks exposed to reading and writing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MSynrjqWp8WsQS38JuZOhc5nBi53zMcJcDHFA56y5Z9VloUUdrcImaLBDVe6jZR0i8eY0KpnYY8Ty4djXzkvoOgxxDYgXpZG0XWFyzAsvgui) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jupyter notebooks
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jupyter notebooks are exposed.

## PoC

```yaml
id: jupyter-notebooks-exposed

info:
  name: Jupyter notebooks exposed to reading and writing
  author: johnk3r
  severity: high
  description: Jupyter notebooks are exposed.
  reference:
    - https://blog.aquasec.com/python-ransomware-jupyter-notebook
  classification:
    cpe: cpe:2.3:a:jupyter:notebook:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: jupyter
    product: notebook
    shodan-query: title:"Home Page - Select or create a notebook"
  tags: jupyter,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 1

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_any(body, '<title>Home Page - Select or create a notebook</title>', '<div> There are no notebooks running. </div>', '/lab/api/settings')"
        condition: and
# digest: 4a0a00473045022005910db6d2ce0d7c7b013b34565d544e7cb1aeb238c0edf1476df64bb2f41e41022100e8cbd6f57fc39ccb3a98a65c4080464e52c4cf18d066e74f1e867095de1d38ef:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jupyter-notebooks-exposed-jupyter-notebooks-exposed-to-reading-and-writing.yaml`](../../pocs/2025/2025_jupyter-notebooks-exposed-jupyter-notebooks-exposed-to-reading-and-writing.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jupyter-notebooks-exposed.yaml
- https://cybersecuritynews.com/hackers-use-discord-for-cc/
- https://thecyberexpress.com/panamorfi-minecraft-ddos-package-jupyter-discord/
- https://www.linkedin.com/posts/luca-teglia-computer-engineer_hackers-use-discord-for-cc-to-exploit-jupyter-activity-7120892515188121600-ikxe
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.0.7
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
