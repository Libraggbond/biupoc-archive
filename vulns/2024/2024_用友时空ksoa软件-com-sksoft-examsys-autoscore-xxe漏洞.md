---
title: 用友时空KSOA软件 com.sksoft.examsys.AutoScore XXE漏洞
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友时空KSOA
published: '2024-07-08 20:16:34'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S3zex4EcBfELj-gQ1TcQy3DcUYWWQd3CESC7MF2SvJsvKjOZ1jd7DDG1CfGwq02DCuNffowVS97iJKMKhcy7rWBcw6MNmXq2j88CijZMRTSiDv7UcWzdPA
references:
- https://stack.chaitin.com/vuldb/detail/a7f49c88-8bdc-4705-9f10-8d4708f3d666
---

# 用友时空KSOA软件 com.sksoft.examsys.AutoScore XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S3zex4EcBfELj-gQ1TcQy3DcUYWWQd3CESC7MF2SvJsvKjOZ1jd7DDG1CfGwq02DCuNffowVS97iJKMKhcy7rWBcw6MNmXq2j88CijZMRTSiDv7UcWzdPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友时空KSOA
- **收录日期**：2024-07-08 20:16:34
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a7f49c88-8bdc-4705-9f10-8d4708f3d666
