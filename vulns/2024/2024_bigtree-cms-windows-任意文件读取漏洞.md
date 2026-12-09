---
title: BigTree-CMS windows 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: microsoft
product: BigTree-CMS
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CYY_LuBM8kvkylKNUgeSXFO28U3LTk8j7ZntOA-3zNXL6uIaMDIr8hza5aUo6bRS5VFIIsTAna2Yll8TdJ2rXYN6XzZhWM0
references:
- https://www.exploit-db.com/exploits/48831
- https://zone.ci/aliyun/ali_nonvd/253690.html
- https://github.com/bigtreecms/BigTree-CMS/issues/392
- https://vulnios.com/threats/cve-2017-9364-critical-vulnerability-cve-2017-9364-bigtreecms-bigtreecms-2026-05-13
- https://www.cdxy.me/?p=765
- https://avd.aliyun.com/search?q=BigTree
- https://github.com/bigtreecms/BigTree-CMS/issues/276
---

# BigTree-CMS windows 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CYY_LuBM8kvkylKNUgeSXFO28U3LTk8j7ZntOA-3zNXL6uIaMDIr8hza5aUo6bRS5VFIIsTAna2Yll8TdJ2rXYN6XzZhWM0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：BigTree-CMS
- **收录日期**：2024-12-24
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/48831
- https://zone.ci/aliyun/ali_nonvd/253690.html
- https://github.com/bigtreecms/BigTree-CMS/issues/392
- https://vulnios.com/threats/cve-2017-9364-critical-vulnerability-cve-2017-9364-bigtreecms-bigtreecms-2026-05-13
- https://www.cdxy.me/?p=765
- https://avd.aliyun.com/search?q=BigTree
- https://github.com/bigtreecms/BigTree-CMS/issues/276
