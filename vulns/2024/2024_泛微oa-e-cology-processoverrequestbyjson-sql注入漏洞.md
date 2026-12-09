---
title: 泛微OA E-cology ProcessOverRequestByJson SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2024-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fsBLBKLf05aEv5NPJpxq-fXcXYbxewW7NX_zjj-2ZVvB7Ug_VK6kQIrn80wS4WAQ90huPpEn6UpOpgYwEzjBqjuzCrWaq3kE4a9WNLrks49hNpLXfw
references:
- https://stack.chaitin.com/vuldb/detail/6fe23af8-67e8-4458-b5d8-6cae24ba50e1
---

# 泛微OA E-cology ProcessOverRequestByJson SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fsBLBKLf05aEv5NPJpxq-fXcXYbxewW7NX_zjj-2ZVvB7Ug_VK6kQIrn80wS4WAQ90huPpEn6UpOpgYwEzjBqjuzCrWaq3kE4a9WNLrks49hNpLXfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2024-07-31
- **PoC 状态**：Not yet public

## 描述

泛微E-cology存在SQL注入漏洞。该漏洞出现在/rest/ofs/ProcessOverRequestByJson 路径中，攻击者可以通过在注入恶意SQL代码来操纵数据库。在攻击者成功利用此漏洞后，可以执行任意SQL命令，从而读取、修改或删除数据库中的敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/6fe23af8-67e8-4458-b5d8-6cae24ba50e1
