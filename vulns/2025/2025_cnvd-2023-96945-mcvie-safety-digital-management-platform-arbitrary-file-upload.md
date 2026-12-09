---
title: 'CNVD-2023-96945: McVie Safety Digital Management Platform - Arbitrary File Upload'
cve: ''
severity: 高危
type: ''
vendor: ''
product: McVie Safety Digital Management Platform
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cnvd/2023/CNVD-2023-96945.yaml
biupoc_url: https://poc.biu.life/ti/bJ_RfY4vEzdjMB6oJayIlS4ICRTZ4nJt3ba8kZ0SHiDGQvtBY1y2QikiS71Ggcv44Xr1o1OxYare-vp0zJjhKjk7Cca_GF1aYQ1eSJSYe-K40mBg3b3OEBcxLpH32A0le9T0JG0W_vqd
references:
- https://pentest-tools.com/vulnerabilities-exploits/mcvie-safety-digital-management-platform-arbitrary-file-upload-cnvd-2023-96945_22516
- https://s4e.io/tools/cnvd-2023-96945-scanner-for-mcvie-safety-platform
- https://github.com/projectdiscovery/nuclei-templates/issues/10821
---

# CNVD-2023-96945: McVie Safety Digital Management Platform - Arbitrary File Upload

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bJ_RfY4vEzdjMB6oJayIlS4ICRTZ4nJt3ba8kZ0SHiDGQvtBY1y2QikiS71Ggcv44Xr1o1OxYare-vp0zJjhKjk7Cca_GF1aYQ1eSJSYe-K40mBg3b3OEBcxLpH32A0le9T0JG0W_vqd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：McVie Safety Digital Management Platform
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jiangsu Maiwei Intelligent Technology Co., Ltd. is a software technology service provider focusing on customized development of software products. There is a file upload vulnerability in Jiangsu Maiwei Intelligent Technology Co., Ltd.'s safe production digital management platform. An attacker can use this vulnerability to gain server permissions.

## PoC

```yaml
id: CNVD-2023-96945

info:
  name: McVie Safety Digital Management Platform - Arbitrary File Upload
  author: DhiyaneshDk
  severity: high
  description: |
    Jiangsu Maiwei Intelligent Technology Co., Ltd. is a software technology service provider focusing on customized development of software products. There is a file upload vulnerability in Jiangsu Maiwei Intelligent Technology Co., Ltd.'s safe production digital management platform. An attacker can use this vulnerability to gain server permissions.
  reference:
    - https://blog.csdn.net/weixin_42628854/article/details/136036109
  metadata:
    verified: true
    max-request: 1
    fofa-query: "安全生产数字化管理平台"
  tags: cnvd,cnvd2023,file-upload,mcvie,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Content/Plugins/uploader/FileChoose.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "选择文件"
          - "提交"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009cbaeedc386a69b34f7a408160f002d985aa2aa75850bb833964061c865402ce0220256332a577351c2d6294795ea7bd173cf61085141346faa30aac9efc6bfb3c68:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cnvd-2023-96945-mcvie-safety-digital-management-platform-arbitrary-file-upload.yaml`](../../pocs/2025/2025_cnvd-2023-96945-mcvie-safety-digital-management-platform-arbitrary-file-upload.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cnvd/2023/CNVD-2023-96945.yaml
- https://pentest-tools.com/vulnerabilities-exploits/mcvie-safety-digital-management-platform-arbitrary-file-upload-cnvd-2023-96945_22516
- https://s4e.io/tools/cnvd-2023-96945-scanner-for-mcvie-safety-platform
- https://github.com/projectdiscovery/nuclei-templates/issues/10821
