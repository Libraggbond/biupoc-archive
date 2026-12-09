---
title: 'exposed-gitmodules: .gitmodules File Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: exposed gitmodules
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-gitmodules.yaml
biupoc_url: https://poc.biu.life/ti/uxrccvzw3eESFNz1uA-h0agrYYoP8iuM-P_TOGfYwhom9mW-7K_5kbkXxehxGAwopi7_wq421Q
references:
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://pentest-tools.com/vulnerabilities-exploits/gitmodules-file-exposed_28444
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/gitmodules-file-exposure-detection-scanner
- https://cve.imfht.com/poc_detail/2caaedd5d4a3bb1bf048c05b157e239eca729413
---

# exposed-gitmodules: .gitmodules File Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uxrccvzw3eESFNz1uA-h0agrYYoP8iuM-P_TOGfYwhom9mW-7K_5kbkXxehxGAwopi7_wq421Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：exposed gitmodules
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

The .gitmodules file was exposed on the web server as part of an accessible .git directory.This exposure indicated a misconfiguration that could have allowed attackers to explore the .git directory further and potentially reconstruct or download the full source code repository.

## PoC

```yaml
id: exposed-gitmodules

info:
  name: .gitmodules File Exposed
  author: pussycat0x
  severity: high
  description: |
    The .gitmodules file was exposed on the web server as part of an accessible .git directory.This exposure indicated a misconfiguration that could have allowed attackers to explore the .git directory further and potentially reconstruct or download the full source code repository.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/git-repository-found/
    - https://pentester.land/tutorials/2018/10/25/source-code-disclosure-via-exposed-git-folder.html
  tags: exposure,git,source-disclosure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.gitmodules"

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body, '[submodule', 'path =', 'url =')"
        condition: and
# digest: 490a0046304402205623d9c27f0a90a201ad0bae20185f23e77dbe849e2e345abdbce467cce6c3fd02202cd61baaa1ad1cf6fb069487deb638d3cc75a429f0fadf91231c317a02f698d6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_exposed-gitmodules-gitmodules-file-exposed.yaml`](../../pocs/2026/2026_exposed-gitmodules-gitmodules-file-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-gitmodules.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://pentest-tools.com/vulnerabilities-exploits/gitmodules-file-exposed_28444
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/gitmodules-file-exposure-detection-scanner
- https://cve.imfht.com/poc_detail/2caaedd5d4a3bb1bf048c05b157e239eca729413
