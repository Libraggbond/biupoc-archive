---
title: FileGator / 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: filegator
product: FileGator
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RiEbMgaVrs0vTDHC49zJMc1mNpzCeOnTGZ40hKrxz7tKI-XulorqlmyvFpfBu4p_2d9PKmkVlRfz
references:
- https://filegator.io/faq/
- https://docs.filegator.io/accounts.html
- https://docs.filegator.io/install.html
- https://saucer-man.com/information_security/437.html
- https://s4e.io/tools/filegator-default-login-scanner
- https://docs.filegator.io/configuration/auth.html
- https://github.com/filegator/filegator
- https://zomro.com/blog/faq/414-ustanovka-individualnogo-parolya-v-filegator
---

# FileGator / 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RiEbMgaVrs0vTDHC49zJMc1mNpzCeOnTGZ40hKrxz7tKI-XulorqlmyvFpfBu4p_2d9PKmkVlRfz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：FileGator
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

FileGator 是一个免费的、 开源的 、可自行托管的 Web 应用程序，用于管理文件和文件夹。FileGator存在默认口令admin/admin123。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://filegator.io/faq/
- https://docs.filegator.io/accounts.html
- https://docs.filegator.io/install.html
- https://saucer-man.com/information_security/437.html
- https://s4e.io/tools/filegator-default-login-scanner
- https://docs.filegator.io/configuration/auth.html
- https://github.com/filegator/filegator
- https://zomro.com/blog/faq/414-ustanovka-individualnogo-parolya-v-filegator
