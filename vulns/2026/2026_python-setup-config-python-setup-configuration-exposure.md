---
title: 'python-setup-config: Python Setup Configuration - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: python setup config
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/python-setup-config.yaml
biupoc_url: https://poc.biu.life/ti/2iSvRykpj2rS6_qxrpyINnmTU7oZyWkwg65GFx2DIupwf7kuaemV62tQAjntthSU9N6p1JbsoZLBRzpuBIIbjWf0DBaq-OGe
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/python-setup-config.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://pentest-tools.com/vulnerabilities-exploits/python-setup-configuration-exposure_28335
---

# python-setup-config: Python Setup Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2iSvRykpj2rS6_qxrpyINnmTU7oZyWkwg65GFx2DIupwf7kuaemV62tQAjntthSU9N6p1JbsoZLBRzpuBIIbjWf0DBaq-OGe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：python setup config
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Python Setup Configuration "setup.py" File was exposed.

## PoC

```yaml
id: python-setup-config

info:
  name: Python Setup Configuration - Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    Python Setup Configuration "setup.py" File was exposed.
  reference:
    - https://www.geeksforgeeks.org/python/what-is-setup-py-in-python/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"setup.py"
  tags: python,py,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup.py"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'import os'
          - 'find_packages'
          - 'setup('
        condition: or

      - type: word
        part: content_type
        words:
          - 'application/octet-stream'
          - 'text/x-python'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206d1c2796452bc09a3328416f4bb96c0d9eed0d2b84e7c6125425e487a9180fd9022100f481445aacce22b9ef7d95ddb874b8c032bf00fd2bf83fd6ebb2429807385ec2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_python-setup-config-python-setup-configuration-exposure.yaml`](../../pocs/2026/2026_python-setup-config-python-setup-configuration-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/python-setup-config.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://pentest-tools.com/vulnerabilities-exploits/python-setup-configuration-exposure_28335
