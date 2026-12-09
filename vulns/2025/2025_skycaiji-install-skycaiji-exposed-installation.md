---
title: 'skycaiji-install: SkyCaiji - Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: skycaiji
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/skycaiji-install.yaml
biupoc_url: https://poc.biu.life/ti/hAScxYA9H5TvtFxZdniCvdFhr2oQ1SbnvkdHEW3s73ppN9_7ZtfW6F6m0FXp0g58tIgTuhukmx86bOkx5ykbvn98
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/zorlan/skycaiji
- https://www.skycaiji.com/
- https://avd.aliyun.com/detail?id=AVD-2022-28096
- https://www.ddosi.org/one-fox-v5/
---

# skycaiji-install: SkyCaiji - Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hAScxYA9H5TvtFxZdniCvdFhr2oQ1SbnvkdHEW3s73ppN9_7ZtfW6F6m0FXp0g58tIgTuhukmx86bOkx5ykbvn98) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：skycaiji
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SkyCaiji was discovered.

## PoC

```yaml
id: skycaiji-install

info:
  name: SkyCaiji - Exposed Installation
  author: pikpikcu
  severity: high
  description: SkyCaiji was discovered.
  metadata:
    max-request: 1
  tags: tech,skycaiji,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/index.php?s=/install/index/index'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>蓝天采集器 SkyCaiji 安装</title>'
          - 'https://www.skycaiji.com'
          - '<a href="/index.php?s=/Install/Index/step1" class="btn btn-lg btn-success">'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008d03d8f5a60702c24c1e39ccc2d6d0d782fb7f9e1680bc47f188bf96ac9adb6c022058279bf8c28633f89dbc2b298d72453f716812b86d0503805fca28482bdc772c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_skycaiji-install-skycaiji-exposed-installation.yaml`](../../pocs/2025/2025_skycaiji-install-skycaiji-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/skycaiji-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/zorlan/skycaiji
- https://www.skycaiji.com/
- https://avd.aliyun.com/detail?id=AVD-2022-28096
- https://www.ddosi.org/one-fox-v5/
