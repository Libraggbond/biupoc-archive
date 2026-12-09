---
title: 'yzmcms-installer: YzmCMS - Installer'
cve: ''
severity: 高危
type: ''
vendor: yzmcms
product: yzmcms installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/yzmcms-installer.yaml
biupoc_url: https://poc.biu.life/ti/HFyR0xZca_dqMAFEBUPjrnaIBGZy4u4m_enfCMnIQQaVc5BWtz9Skvfrl99CQSbkEJhkXXfD
references:
- https://github.com/yzmcms/yzmcms
- https://www.yzmcms.com/xiazai/
- https://www.yzmcms.com/
- http://doc.yzmcms.com/anzhuang.html
- https://github.com/projectdiscovery/nuclei-templates
- https://www.cnblogs.com/romanticcrystal/p/16418885.html
---

# yzmcms-installer: YzmCMS - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HFyR0xZca_dqMAFEBUPjrnaIBGZy4u4m_enfCMnIQQaVc5BWtz9Skvfrl99CQSbkEJhkXXfD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：yzmcms installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

YzmCMS is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: yzmcms-installer

info:
  name: YzmCMS - Installer
  author: ritikchaddha
  severity: high
  description: YzmCMS is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:yzmcms:yzmcms:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: yzmcms
    product: yzmcms
    shodan-query: title:"YzmCMS"
    fofa-query: title="YzmCMS"
  tags: misconfig,yzmcms,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/application/install/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '安装程序 - YzmCMS'
          - 'YzmCMS'
        condition: or

      - type: word
        part: body
        words:
          - '/index.php?step=2'
          - '/install.css'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022035a1cbe478c61a0a4859f8708d5fdad37fca7cba43fde472a26abee5e900a92902210094abc054ca43cc3451125fa7a0d346bf109ac51204c117a63b589db493a8e577:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_yzmcms-installer-yzmcms-installer.yaml`](../../pocs/2025/2025_yzmcms-installer-yzmcms-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/yzmcms-installer.yaml
- https://github.com/yzmcms/yzmcms
- https://www.yzmcms.com/xiazai/
- https://www.yzmcms.com/
- http://doc.yzmcms.com/anzhuang.html
- https://github.com/projectdiscovery/nuclei-templates
- https://www.cnblogs.com/romanticcrystal/p/16418885.html
