---
title: 泛微OA FileDownloadLocation SQL注入绕过漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pblCYhKK7K60Y4yevfvwW23s_B18e2RSgzGHCYe7y-yQRrv3JFtei-BxdTIdYgAMqsY8eHF54Owu4rEjV1tFDvrMXo-lONVtSQISidje
references:
- https://stack.chaitin.com/vuldb/detail/86e697bf-7200-466d-8d49-64288f722880
---

# 泛微OA FileDownloadLocation SQL注入绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pblCYhKK7K60Y4yevfvwW23s_B18e2RSgzGHCYe7y-yQRrv3JFtei-BxdTIdYgAMqsY8eHF54Owu4rEjV1tFDvrMXo-lONVtSQISidje) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

泛微OA存在SQL注入漏洞。该漏洞出现在/weaver/weaver.email.FileDownloadLocation路径中，攻击者可以通过在注入恶意SQL代码来操纵数据库。在攻击者成功利用此漏洞后，可以执行任意SQL命令，从而读取、修改或删除数据库中的敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/86e697bf-7200-466d-8d49-64288f722880
