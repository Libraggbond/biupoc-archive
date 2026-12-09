---
title: 'shellscripts: Public shellscripts'
cve: ''
severity: 低危
type: ''
vendor: ''
product: shellscripts
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/shellscripts.yaml
biupoc_url: https://poc.biu.life/ti/UsGd0pmEs0QCXCGkrPdfF8m9HPwE9oeUuWUTy8dwSknnc-2CAvFO0NMVoshWkdvw
references:
- https://github.com/mdichirico/public-shell-scripts
- https://github.com/jonaski/shellscripts
- https://github.com/janosgyerik/shellscripts
- https://github.com/miguelgfierro/scripts
- https://github.com/topics/shell-scripts
---

# shellscripts: Public shellscripts

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UsGd0pmEs0QCXCGkrPdfF8m9HPwE9oeUuWUTy8dwSknnc-2CAvFO0NMVoshWkdvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：shellscripts
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template checks exposure of bash scripts.

## PoC

```yaml
id: shellscripts

info:
  name: Public shellscripts
  author: panch0r3d
  severity: low
  description: This template checks exposure of bash scripts.
  metadata:
    max-request: 27
  tags: bash,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/.build.sh"
        - "/.jenkins.sh"
        - "/.travis.sh"
        - "/install.sh"
        - "/update.sh"
        - "/upload.sh"
        - "/config.sh"
        - "/build.sh"
        - "/setup.sh"
        - "/run.sh"
        - "/backup.sh"
        - "/compile.sh"
        - "/env.sh"
        - "/init.sh"
        - "/startup.sh"
        - "/wp-setup.sh"
        - "/deploy.sh"
        - "/aws.sh"
        - "/reminder.sh"
        - "/mysqlbackup.sh"
        - "/dev2local.sh"
        - "/local2dev.sh"
        - "/local2prod.sh"
        - "/prod2local.sh"
        - "/rsync.sh"
        - "/sync.sh"
        - "/test.sh"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - ".*?bin.*?sh"
          - ".*?bin.*?bash"
        condition: or

      - type: word
        part: header
        words:
          - "application/x-sh"
          - "text/plain"
          - "text/x-sh"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206a3202db60253bd4e0599e1d8ceecda2a52ba3074c3489757e7c64a4561d6b26022100d0b6003a9c369b5e20070d6f183181b4c1413ccc304a606e409b9b1024c7dbee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shellscripts-public-shellscripts.yaml`](../../pocs/2025/2025_shellscripts-public-shellscripts.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/shellscripts.yaml
- https://github.com/mdichirico/public-shell-scripts
- https://github.com/jonaski/shellscripts
- https://github.com/janosgyerik/shellscripts
- https://github.com/miguelgfierro/scripts
- https://github.com/topics/shell-scripts
