---
title: 'vite-config: Vite Configuration - File Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: vite-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/vite-config.yaml
biupoc_url: https://poc.biu.life/ti/wE8moEBMDcllg3pxq_sw6IDwDy8HdEXdlmalrld7DXjz_8TFuPLs5MxU_Gs7YrY_NPns9xc0lQB2OvG70QA-rNes
references:
- https://www.scribd.com/document/750003702/nykaa
- https://nsfocusglobal.com/vite-arbitrary-file-read-vulnerability-cve-2025-30208/
- https://vite.dev/config/
- https://github.com/vitejs/vite/issues/21592
- https://stackoverflow.com/questions/66389043/how-can-i-use-vite-env-variables-in-vite-config-js
- https://vite.dev/guide/env-and-mode
---

# vite-config: Vite Configuration - File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wE8moEBMDcllg3pxq_sw6IDwDy8HdEXdlmalrld7DXjz_8TFuPLs5MxU_Gs7YrY_NPns9xc0lQB2OvG70QA-rNes) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：vite-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The vite.config.js file is used to customize the behavior of Vite and specify various settings for your project.

## PoC

```yaml
id: vite-config

info:
  name: Vite Configuration - File Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    The vite.config.js file is used to customize the behavior of Vite and specify various settings for your project.
  reference:
    - https://vitejs.dev/config/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"vite.config.js"
  tags: devops,exposure,files,vite,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/vite.config.js"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'export default defineConfig'
          - 'plugins:'
          - 'laravel'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207fc1c6bd8c7dfc386a3f17328d4eba58fc463db6b454256e3d8595fee5c1c06e0221008f3d940bd26f42573d6f2fe469bd045b9f9cd516eef31cc26c9b2053e28d0acd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vite-config-vite-configuration-file-exposure.yaml`](../../pocs/2025/2025_vite-config-vite-configuration-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/vite-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://nsfocusglobal.com/vite-arbitrary-file-read-vulnerability-cve-2025-30208/
- https://vite.dev/config/
- https://github.com/vitejs/vite/issues/21592
- https://stackoverflow.com/questions/66389043/how-can-i-use-vite-env-variables-in-vite-config-js
- https://vite.dev/guide/env-and-mode
