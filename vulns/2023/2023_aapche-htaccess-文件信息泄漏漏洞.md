---
title: Aapche .htaccess 文件信息泄漏漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: Aapche
published: '2023-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c7a4pIc6FsP85OQOxW3ZBkBPy3HaVy1kei9631HEQ7xmlPc-11CPL6Cz_lVgmHx1p3qIH1NBKvbkzDXMqpf5UQ
references:
- https://gobysec.net/updates#Aapche
---

# Aapche .htaccess 文件信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c7a4pIc6FsP85OQOxW3ZBkBPy3HaVy1kei9631HEQ7xmlPc-11CPL6Cz_lVgmHx1p3qIH1NBKvbkzDXMqpf5UQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：Aapche
- **收录日期**：2023-12-22
- **PoC 状态**：Not yet public

## 描述

.htaccess 文件是 Apache 中有一种特殊的文件，其提供了针对目录改变配置的方法，即在一个特定的文档目录中放置一个包含一条或多条指令的文件，以作用于此目录及其所有子目录。.htaccess 文件内容的泄露可能会导致服务器配置信息暴露，权限控制被绕过等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Aapche
